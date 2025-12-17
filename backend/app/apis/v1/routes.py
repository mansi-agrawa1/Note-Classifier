from fastapi import APIRouter, UploadFile, File, HTTPException
from app.services.audio_analysis import VoiceAnalyzerService
from app.services.recommendations import RecommendationService
from app.models.recommendation_model import (
    AudioAnalysisResult, Recommendation, RangeAnalysisResult
)

router = APIRouter()

voice_analyzer = VoiceAnalyzerService()
recommendation_service = RecommendationService()
pitch_history = []

@router.post("/analyze", response_model=AudioAnalysisResult)
async def analyze_audio(file: UploadFile = File(...)):
    if file.content_type not in ["audio/wav", "audio/webm", "audio/mpeg"]:
        raise HTTPException(status_code=400, detail="Unsupported audio format")

    audio_bytes = await file.read()
    pitch_data = voice_analyzer.analyze_pitch(audio_bytes)
    pitch_history.append(pitch_data)
    return pitch_data

@router.get("/range", response_model=RangeAnalysisResult)
async def get_range():
    range_data = voice_analyzer.analyze_range(pitch_history)
    return range_data

@router.get("/recommendation", response_model=Recommendation)
async def get_recommendation():
    range_data = voice_analyzer.analyze_range(pitch_history)
    latest_pitch = pitch_history[-1] if pitch_history else {"pitch": None}
    recommendation = recommendation_service.get_recommendation(latest_pitch, range_data)
    return recommendation