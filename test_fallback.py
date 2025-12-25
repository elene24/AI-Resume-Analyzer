from src.backend.providers.gemini_provider import GeminiProvider
from src.backend.providers.router import SimpleRouter

router = SimpleRouter([GeminiProvider()])
print(router.generate("Write a haiku about artificial intelligence").content)
