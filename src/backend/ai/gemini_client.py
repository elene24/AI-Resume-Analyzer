from google import genai
import os

def get_gemini_client():
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY is not set!")

    return genai.Client(api_key=api_key)
