from fastapi import FastAPI, HTTPException
from database import users
from auth import hash_password, verify_password, create_token
from model import recommend_videos
import requests

app = FastAPI()
YOUTUBE_API_KEY = "https://www.googleapis.com/youtube/v3"

@app.post("/register")
def register(user: dict):
    if users.find_one({"email": user["email"]}):
        raise HTTPException(status_code=400, detail="User exists")
    user["password"] = hash_password(user["password"])
    users.insert_one(user)
    return {"msg": "Registered"}

@app.post("/login")
def login(user: dict):
    db_user = users.find_one({"email": user["email"]})
    if not db_user or not verify_password(user["password"], db_user["password"]):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    token = create_token({"sub": user["email"]})
    return {"access_token": token}

@app.get("/recommend")
def recommend(mood: str):
    recs = recommend_videos(mood)
    results = []
    for r in recs:
        url = f"https://www.googleapis.com/youtube/v3/search?part=snippet&q={r['title']}&key={YOUTUBE_API_KEY}"
        res = requests.get(url).json()
        for item in res.get("items", []):
            results.append({
                "title": item["snippet"]["title"],
                "thumbnail": item["snippet"]["thumbnails"]["default"]["url"],
                "url": f"https://www.youtube.com/watch?v={item['id'].get('videoId','')}"
            })
    return results
