from pydantic import BaseModel

class AudioAnalysisResult(BaseModel):
    pitch: float | None
    confidence: float

class RangeAnalysisResult(BaseModel):
    min_pitch: float | None
    max_pitch: float | None

class Recommendation(BaseModel):
    suggested_exercise: str
    current_pitch: float | None
    range: RangeAnalysisResult