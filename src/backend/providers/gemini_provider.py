from src.backend.ai.gemini_client import get_gemini_client
from src.backend.providers.base_provider import LLMProvider, ProviderResponse, ProviderError
import time

class GeminiProvider(LLMProvider):

    def __init__(self, model="models/gemini-2.5-flash"):
        super().__init__(api_key="GEMINI", model=model)
        self.client = get_gemini_client()

    def generate(self, prompt: str, max_tokens: int = 500) -> ProviderResponse:
        start = time.time()

        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt
        )

        text = getattr(response, "text", str(response))
        latency = (time.time() - start) * 1000
        tokens = len(text.split()) * 1.3

        return ProviderResponse(
            content=text,
            model=self.model,
            tokens_used=int(tokens),
            cost=0.0,
            latency_ms=latency
        )

    def classify_error(self, error: Exception) -> ProviderError:
        return ProviderError("api_error", str(error))
