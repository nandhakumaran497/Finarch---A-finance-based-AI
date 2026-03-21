# backend/services/scoring_service.py
import torch
from ..ml.scoring import ScoreModel

model = ScoreModel()  # (A simple torch model defined below)

def calculate_score(request):
    # Convert input to tensor and get model output
    input_tensor = torch.tensor([[request.amount]], dtype=torch.float32)
    with torch.no_grad():
        output = model(input_tensor)
    return float(output.item())
