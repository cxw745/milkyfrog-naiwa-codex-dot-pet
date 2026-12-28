import torch
from torch import nn


class Compact(nn.Module):
    def __init__(self):
        super().__init__()
        layers = [nn.Conv2d(3, 64, 3, padding=1), nn.PReLU(64)]
        for index in range(32):
            layers.append(nn.Conv2d(64, 64, 3, padding=1))
            layers.append(nn.PReLU(64))
        layers.append(nn.Conv2d(64, 48, 3, padding=1))
        self.body = nn.Sequential(*layers)

    def forward(self, x):
        residual = nn.functional.pixel_shuffle(self.body(x), 4)
        return nn.functional.interpolate(x, scale_factor=4.0, mode="nearest") + residual


network = Compact()
network.load_state_dict(torch.load("general.pth", map_location="cpu", weights_only=True)["params"])
torch.jit.freeze(torch.jit.script(network.eval())).save("compact.pt")
