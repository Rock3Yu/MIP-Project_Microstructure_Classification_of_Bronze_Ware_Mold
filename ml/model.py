import torch
from torch import nn


class MixNet(nn.Module):
    def __init__(self) -> None:
        super().__init__()
        self.conv1 = nn.Sequential(
            # 1 * 256 * 256
            nn.Conv2d(in_channels=1, out_channels=4, kernel_size=3, stride=1, padding=1),
            # 4 * 256 * 256
            nn.MaxPool2d(kernel_size=2, stride=2),
            # 4 * 128 * 128
            nn.ReLU(),
            nn.BatchNorm2d(4),
            nn.Conv2d(in_channels=4, out_channels=16, kernel_size=5, stride=2, padding=2),
            # 16 * 64 * 64
            nn.MaxPool2d(kernel_size=2, stride=2),
            # 16 * 32 * 32
            nn.ReLU(),
            nn.BatchNorm2d(16)
        )

        self.incp1 = nn.Sequential(
            nn.Conv2d(in_channels=16, out_channels=32, kernel_size=1),
            nn.ReLU(),
            nn.BatchNorm2d(32),
            nn.Conv2d(in_channels=32, out_channels=32, kernel_size=3, stride=2, padding=1),
            nn.ReLU(),
            nn.BatchNorm2d(32)
            # 32 * 16 * 16        
        )
        self.incp2 = nn.Sequential(
            nn.Conv2d(in_channels=16, out_channels=32, kernel_size=1),
            nn.ReLU(),
            nn.BatchNorm2d(32),
            nn.Conv2d(in_channels=32, out_channels=32, kernel_size=5, stride=2, padding=2),
            nn.ReLU(),
            nn.BatchNorm2d(32)
            # 32 * 16 * 16
        )
        self.incp3 = nn.Sequential(
            nn.MaxPool2d(kernel_size=2, stride=2)
            # 16 * 16 * 16
        )

        self.conv2 = nn.Sequential(
            # 80 * 16 * 16
            nn.Conv2d(in_channels=80, out_channels=128, kernel_size=3, stride=1, padding=1),
            # 128 * 16 * 16
            nn.ReLU(),
            nn.BatchNorm2d(128),
        )

        self.res1 = nn.Sequential(
            # 128 * 16 * 16
            nn.Conv2d(in_channels=128, out_channels=128, kernel_size=3, stride=1, padding=1),
            # 128 * 16 * 16
            nn.ReLU(),
            nn.BatchNorm2d(128),
            nn.Conv2d(in_channels=128, out_channels=128, kernel_size=5, stride=1, padding=2),
            nn.ReLU(),
            nn.BatchNorm2d(128),
        )
        self.res2 = nn.Sequential(
            # 128 * 16 * 16
            nn.Conv2d(in_channels=128, out_channels=128, kernel_size=3, stride=1, padding=1),
            # 128 * 16 * 16
            nn.ReLU(),
            nn.BatchNorm2d(128),
            nn.Conv2d(in_channels=128, out_channels=128, kernel_size=5, stride=1, padding=2),
            nn.ReLU(),
            nn.BatchNorm2d(128),
        )
        self.res3 = nn.Sequential(
            # 128 * 16 * 16
            nn.Conv2d(in_channels=128, out_channels=128, kernel_size=3, stride=1, padding=1),
            # 128 * 16 * 16
            nn.ReLU(),
            nn.BatchNorm2d(128),
            nn.Conv2d(in_channels=128, out_channels=128, kernel_size=5, stride=1, padding=2),
            nn.ReLU(),
            nn.BatchNorm2d(128),
        )

        self.conv3 = nn.Sequential(
            # 128 * 16 * 16
            nn.Conv2d(in_channels=128, out_channels=256, kernel_size=3, stride=2, padding=1),
            # 256 * 8 * 8
            nn.MaxPool2d(kernel_size=2, stride=2),
            # 256 * 4 * 4
            nn.ReLU(),
            nn.BatchNorm2d(256),
            nn.Conv2d(in_channels=256, out_channels=512, kernel_size=3, stride=2, padding=1),
            # 512 * 2 * 2
            nn.MaxPool2d(kernel_size=2, stride=1),
            # 512 * 1 * 1
            nn.ReLU(),
        )

        self.linear = nn.Sequential(
            nn.Linear(512, 128),
            nn.ReLU(),
            nn.Linear(128, 16),
            nn.ReLU(),
            nn.Linear(16, 2),
            nn.Softmax(dim=0),
        )

    def forward(self, x):
        x = self.conv1(x)
        x1 = self.incp1(x)
        x2 = self.incp2(x)
        x3 = self.incp3(x)
        x = torch.cat((x1, x2, x3), dim=1)
        # 80 * 16 * 16
        x = self.conv2(x)
        x = self.res1(x) + x
        x = self.res2(x) + x
        x = self.res3(x) + x
        x = self.conv3(x)
        # print(x.shape)
        x = self.linear(x.reshape([x.shape[0], -1]))
        # print(x.shape)
        return x
