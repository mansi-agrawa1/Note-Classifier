class RecommendationService:
    def __init__(self):
        self.practice_tips = [
            "Practice diaphragmatic breathing to support your voice.",
            "Warm up with lip trills and sirens.",
            "Use a piano to match pitch during scales.",
            "Stay hydrated and keep good posture while singing.",
        ]

    def get_recommendation(self, pitch_data, range_data):
        recommendation = self.practice_tips[hash(str(pitch_data)) % len(self.practice_tips)]
        return {
            "suggested_exercise": recommendation,
            "current_pitch": pitch_data.get("pitch"),
            "range": range_data,
        }