import math
from pathlib import Path

import numpy as np
import torch
from PIL import Image, ImageChops
from torch.nn import functional as F

from IFNet_HDv3 import IFNet
from model.warplayer import warp


def load_rife(checkpoint):
    torch.set_num_threads(1)
    torch.set_num_interop_threads(1)
    model = IFNet().eval()
    params = torch.load(checkpoint, weights_only=True, map_location="cpu")
    # 只读取推理模块，忽略训练阶段使用的教师网络。
    model.load_state_dict({k: params["module." + k] for k in model.state_dict()})
    return model


def paths_for_action(root, number):
    folder, = (Path(root) / "client-keys").glob(f"NW_A{number:02d}_*")
    return sorted(folder.glob("*.png"))


def rgba_tensor(image):
    channels = torch.from_numpy(np.array(image)).float().permute(2, 0, 1).unsqueeze(0) / 255
    alpha = channels[:, 3:4]
    return torch.cat((channels[:, :3] * alpha, alpha), 1)


def track_image(premultiplied, scale):
    # 只用有底色的 BGR 估计运动。原始透明度和颜色用同一组运动向量重采样。
    matte = premultiplied.new_tensor([0.40, 0.32, 0.27]).view(1, 3, 1, 1)
    signal = premultiplied[:, [2, 1, 0]] + matte * (1 - premultiplied[:, 3:])
    if scale > 1:
        signal = F.interpolate(signal, scale_factor=scale, mode="bicubic", align_corners=False)
    if scale < 1:
        signal = F.interpolate(signal, scale_factor=scale, mode="area")
    height, width = signal.shape[-2:]
    return F.pad(signal, (0, (-width) % 64, 0, (-height) % 64), mode="replicate")


def resolve(pixels):
    alpha = pixels[:, 3:]
    colors = pixels[:, :3] / alpha.clamp_min(1 / 255)
    channels = torch.cat([colors, alpha], dim=1)
    output = channels[0].permute(1, 2, 0).mul(255).round().clamp(0, 255).byte()
    return Image.fromarray(output.numpy())


def estimate(model, pair, left, t, scale):
    motion, mask, _ = model(pair, t, [16, 8, 4, 2, 1])
    height, width = left.shape[-2:]
    vectors = motion[-1][:, :, :int(height*scale), :int(width*scale)]
    confidence = mask[:, :, :int(height*scale), :int(width*scale)]
    if scale != 1:
        vectors = F.interpolate(vectors, (height, width), mode="bilinear", align_corners=False) / scale
        confidence = F.interpolate(confidence, (height, width), mode="bilinear", align_corners=False)
    return vectors, confidence


def inbetween(left, right, vectors, confidence, phase=None):
    if phase is None:
        blend = confidence.sigmoid()
        a = warp(left, vectors[:, :2])
        b = warp(right, vectors[:, 2:])
    else:
        # 极短的托腮行程在直接推理时会合并相邻时刻。按中间时刻的速度采样，保留亚像素位移。
        blend = (confidence + math.log((1-phase) / phase)).sigmoid()
        a = warp(left, vectors[:, :2] * (2 * phase))
        b = warp(right, vectors[:, 2:] * (2 * (1-phase)))
    return resolve(a * blend + b * (1 - blend))


def motion_bounds(first, last):
    # 从两张完整原帧识别变化范围。范围外保留原像素，避免静止的脚趾抖动。
    difference = ImageChops.difference(first, last)
    x0, y0, x1, y1 = difference.getbbox(alpha_only=False)
    return (max(0, x0 - 40), max(0, y0 - 40),
            min(first.width, x1 + 40), min(first.height, y1 + 40))


def animate_pair(model, start, end, steps, curve, scale):
    with Image.open(start) as source, Image.open(end) as target:
        yield source.copy()
        if steps == 1:
            return
        original = source.convert("RGBA")
        final = target.convert("RGBA")
        region = motion_bounds(original, final)
        left = rgba_tensor(original.crop(region))
        right = rgba_tensor(final.crop(region))
    pair = torch.cat([track_image(left, scale), track_image(right, scale)], dim=1)
    short_stroke = scale > 1 and steps > 4
    if short_stroke:
        vectors, confidence = estimate(model, pair, left, 0.5, scale)
    for index in range(1, steps):
        t = index / steps
        phase = t + curve * t * (1 - t) * (2*t - 1)
        frame = original.copy()
        if short_stroke:
            sample = inbetween(left, right, vectors, confidence, phase)
        else:
            vectors, confidence = estimate(model, pair, left, phase, scale)
            sample = inbetween(left, right, vectors, confidence)
        frame.paste(sample, region)
        yield frame


def sequence(model, paths, ticks, length, curve, scale):
    for i, frame in enumerate(paths):
        following = (i + 1) % len(paths)
        end = ticks[following] if following else length
        yield from animate_pair(model, frame, paths[following], end - ticks[i], curve, scale)
