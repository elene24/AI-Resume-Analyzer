from src.backend.utils.cache import cached
from .gemini_client import get_gemini_client

import os
os.environ["DISABLE_CACHE"] = "1"

# -------------------------------
# MODEL CASCADING
# -------------------------------

def pick_model(message: str) -> str:
    msg = message.lower()

    # Cheap model for simple tasks
    if len(msg) < 300 or "summarize" in msg or "extract" in msg:
        return "models/gemini-2.5-flash"

    # Complex resume processing → high-quality model
    if "resume" in msg or "compare" in msg or "score" in msg:
        return "models/gemini-2.5-pro"

    # Default fallback
    return "models/gemini-2.5-flash"

# -------------------------------
# CACHED LLM CALL
# -------------------------------

@cached
def call_gemini(model: str, contents: str) -> str:
    client = get_gemini_client()

    response = client.models.generate_content(
        model=model,
        contents=contents,
    )

    return getattr(response, "text", str(response))



# -------------------------------
# PUBLIC ENTRYPOINT
# -------------------------------
def handle_user_message(user_message: str) -> str:
    # Debug print — shows which model is chosen
    model = pick_model(user_message)
    print("USING MODEL:", model)

    try:
        # Actual Gemini call (cached)
        result = call_gemini(model, user_message)
        return result or "⚠️ No response text returned."
    
    except Exception as e:
        # SHOW the real error — do NOT hide it
        print("ERROR INSIDE handle_user_message():", e)
        raise
 
