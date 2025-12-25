from google import genai
from dotenv import load_dotenv
import os

load_dotenv()   # <-- THIS line loads your .env file

def get_gemini_client():
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY is not set!")
    return genai.Client(api_key=api_key)
