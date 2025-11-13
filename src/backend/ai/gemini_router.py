from .gemini_client import get_gemini_client

def handle_user_message(user_message: str) -> str:
    """
    Sends a user message to the Gemini model and returns the model's reply.
    """

    client = get_gemini_client()

    try:
        response = client.models.generate_content(
            model="models/gemini-2.5-flash",
            contents=user_message,
        )

        return response.text or "⚠️ No response text returned."

    except Exception as e:
        # Safe fallback for any API error
        return f"Error: {str(e)}"
