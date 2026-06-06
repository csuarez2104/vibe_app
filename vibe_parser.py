import anthropic, json, os

client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

def parse_vibe(vibe_text: str) -> dict:
    prompt = f"""
    The user wants songs that match this vibe: "{vibe_text}"

    Return a JSON object with these Spotify audio feature targets (all floats 0.0–1.0 unless noted):
    - valence (0=sad, 1=happy)
    - energy (0=calm, 1=intense)
    - danceability (0=still, 1=danceable)
    - acousticness (0=electronic, 1=acoustic)
    - tempo (BPM as integer, e.g. 80)
    - genre (one Spotify seed genre string, e.g. "indie", "pop", "jazz")

    Respond with ONLY valid JSON, no explanation.
    """
    response = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=300,
        messages=[{"role": "user", "content": prompt}]
    )
    return json.loads(response.content[0].text)