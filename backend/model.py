videos = [
    {"title": "Relaxing music", "mood": "relaxed"},
    {"title": "Workout motivation", "mood": "energetic"},
    {"title": "Comedy clips", "mood": "happy"},
]

def recommend_videos(user_mood):
    return [v for v in videos if v["mood"] == user_mood] or videos
