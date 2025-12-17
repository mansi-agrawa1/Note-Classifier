import numpy as np
from scipy.fft import fft

class VoiceAnalyzerService:
    def __init__(self):
        pass

    def analyze_pitch(self, audio_bytes: bytes):
        """
        Simple example: Convert raw PCM byte data to a NumPy array,
        compute a FFT to estimate pitch. In real-world scenarios,
        additional preprocessing is needed.
        """
        audio = np.frombuffer(audio_bytes, dtype=np.int16)
        if len(audio) == 0:
            return {"pitch": None, "confidence": 0.0}

        fft_result = np.abs(fft(audio))
        freq_bin = np.argmax(fft_result)
        # Placeholder frequency calculation
        sample_rate = 44100  # assume 44.1kHz
        frequency = freq_bin * sample_rate / len(audio)
        return {
            "pitch": round(float(frequency), 2),
            "confidence": 0.9,  # placeholder confidence
        }

    def analyze_range(self, pitch_history):
        if not pitch_history:
            return {"min_pitch": None, "max_pitch": None}

        pitches = [p["pitch"] for p in pitch_history if p["pitch"]]
        if not pitches:
            return {"min_pitch": None, "max_pitch": None}

        return {
            "min_pitch": min(pitches),
            "max_pitch": max(pitches),
        }