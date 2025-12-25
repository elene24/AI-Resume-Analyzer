from src.backend.providers.gemini_provider import GeminiProvider
from src.backend.providers.router import SimpleRouter

def get_router():
    return SimpleRouter([GeminiProvider()])
