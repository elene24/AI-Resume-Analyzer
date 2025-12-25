import time
from typing import List
from .base_provider import LLMProvider, ProviderResponse

class SimpleRouter:
    def __init__(self, providers: List[LLMProvider], max_retries: int = 3):
        self.providers = providers
        self.max_retries = max_retries

    def generate(self, prompt: str, max_tokens: int = 500) -> ProviderResponse:
        for provider in self.providers:
            for retry in range(self.max_retries):
                try:
                    print(f"Trying {provider.model} (attempt {retry+1})")
                    return provider.generate(prompt, max_tokens)
                except Exception as e:
                    error = provider.classify_error(e)
                    print(f"Failed: {error.error_type}")

                    if error.error_type == "rate_limit" and retry < self.max_retries - 1:
                        wait = 2 ** retry
                        print(f"Waiting {wait}s...")
                        time.sleep(wait)
                        continue

                    if error.error_type == "invalid_request":
                        raise Exception("Invalid request")

                    break
        raise Exception("All providers failed")
