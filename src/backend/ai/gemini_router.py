from src.backend.utils.cache import cached
from src.backend.providers.llm_engine import get_router

import os
os.environ["DISABLE_CACHE"] = "1"

router = get_router()

# -------------------------------
# MODEL CASCADING (kept as intent routing)
# -------------------------------

def pick_model(message: str) -> str:
    msg = message.lower()

    if len(msg) < 300 or "summarize" in msg or "extract" in msg:
        return "fast"

    if "resume" in msg or "compare" in msg or "score" in msg:
        return "quality"

    return "fast"

# -------------------------------
# CACHED MULTI-VENDOR CALL
# -------------------------------

@cached
def call_llm(contents: str) -> str:
    result = router.generate(contents)
    return result.content

# -------------------------------
# PUBLIC ENTRYPOINT
# -------------------------------

def handle_user_message(user_message: str) -> str:
    print("ROUTER MODE:", pick_model(user_message))

    try:
        return call_llm(user_message) or "⚠️ No response text returned."
    except Exception as e:
        print("ERROR INSIDE handle_user_message():", e)
        raise
