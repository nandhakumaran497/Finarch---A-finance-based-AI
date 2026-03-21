# ml/scoring.py
import torch
import torch.nn as nn

class ScoreModel(nn.Module):
    def __init__(self):
        super().__init__()
        self.linear = nn.Linear(1, 1)

    def forward(self, x):
        return torch.sigmoid(self.linear(x)) * 100
