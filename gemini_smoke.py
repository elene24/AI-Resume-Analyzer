from src.backend.ai.gemini_client import get_gemini_client

client = get_gemini_client()
print("CLIENT:", client)

response = client.models.generate_content(
    model="models/gemini-2.5-flash",
    contents="Write a haiku about winter"
)

print("TEXT:", getattr(response, "text", response))
