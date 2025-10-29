"""
Handles Gemini model initialization with automatic fallback.
First tries gemini-1.5; if unavailable, falls back to gemini-2.0-flash.
"""

import os
from google import genai
from google.genai.types import HttpOptions, GenerateContentConfig

def get_gemini_client():
    try:
        client = genai.Client(http_options=HttpOptions(api_version="v1"))
        print("[INFO] Gemini client initialized (Vertex AI).")
        return client
    except Exception as e:
        print(f"[WARN] Could not init Gemini client: {e}")
        return None

def generate_text(prompt: str, model="models/gemini-1.5", temperature: float = 0):
    """Generic text generation using Gemini with fallback."""
    client = get_gemini_client()
    models_to_try = [model, "models/gemini-2.0-flash"]
    last_err = None

    for m in models_to_try:
        try:
            resp = client.models.generate_content(
                model=m,
                contents=prompt,
                config=GenerateContentConfig(temperature=temperature, max_output_tokens=800),
            )
            return resp.text
        except Exception as e:
            last_err = e
            print(f"[WARN] Model {m} failed → trying next... ({e})")

    raise RuntimeError(f"All Gemini model calls failed. Last error: {last_err}")
