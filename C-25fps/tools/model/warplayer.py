from functools import lru_cache

import torch
from torch.nn import functional as F


@lru_cache(maxsize=4)
def grid(height, width):
    y = torch.linspace(-1, 1, height)
    x = torch.linspace(-1, 1, width)
    rows, columns = torch.meshgrid(y, x, indexing="ij")
    return torch.stack((columns, rows), dim=-1)


def warp(image, flow):
    height, width = flow.shape[-2:]
    scale = flow.new_tensor([2 / (width - 1), 2 / (height - 1)])
    coordinates = grid(height, width) + flow.permute(0, 2, 3, 1) * scale
    return F.grid_sample(image, coordinates, mode="bilinear", padding_mode="border", align_corners=True)
