import os
from google import genai

def create_client():
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY not set")

    return genai.Client(api_key=api_key)
