import spotipy, os
from spotipy.oauth2 import SpotifyClientCredentials

def get_recommendations(features: dict) -> list:
    sp = spotipy.Spotify(auth_manager=SpotifyClientCredentials(
        client_id=os.getenv("SPOTIFY_CLIENT_ID"),
        client_secret=os.getenv("SPOTIFY_CLIENT_SECRET")
    ))

    results = sp.recommendations(
        seed_genres=[features.get("genre", "pop")],
        limit=10,
        target_valence=features.get("valence"),
        target_energy=features.get("energy"),
        target_danceability=features.get("danceability"),
        target_acousticness=features.get("acousticness"),
        target_tempo=features.get("tempo"),
    )

    return [
        {
            "name": t["name"],
            "artist": t["artists"][0]["name"],
            "url": t["external_urls"]["spotify"],
            "preview_url": t["preview_url"],
        }
        for t in results["tracks"]
    ]