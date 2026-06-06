from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dotenv import load_dotenv
from vibe_parser import parse_vibe
from spotify_client import get_recommendations

load_dotenv()
app = FastAPI()

app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

class VibeRequest(BaseModel):
    vibe: str

@app.post("/recommend")
def recommend(req: VibeRequest):
    features = parse_vibe(req.vibe)
    songs = get_recommendations(features)
    return {"features": features, "songs": songs}