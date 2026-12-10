"""Models available through the prototype session API."""

from .base import HarnessAnalyzer, LocatedPoint, VisionModel
from .simulated import SimulatedModel
from .workers import WorkerModel

_MODELS: list[VisionModel] = [
    SimulatedModel(),
    WorkerModel("yolo", "yolo26n-pose", "YOLO pose + ByteTrack", "Aadi",
                "Tracks explicitly selected players continuously; ankle midpoint positions."),
    WorkerModel("mediapipe", "pose-landmarker-lite", "MediaPipe Pose Landmarker", "Nishaant",
                "One detected pose per sample; heel positions. No selected-player identity lock."),
    WorkerModel("gemini", "gemini-3.8-flash", "Gemini 3.8 Flash", "Liam",
                "Estimates one near-side player’s foot position from sampled frames sent to Google."),
]

MODELS: dict[str, VisionModel] = {m.id: m for m in _MODELS}


def get_model(model_id: str) -> VisionModel | None:
    return MODELS.get(model_id)


__all__ = ["HarnessAnalyzer", "LocatedPoint", "MODELS", "VisionModel", "get_model"]
