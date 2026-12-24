import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

SYSTEM_PROMPT = """
You are Guardian AI inside the OneTapGuardian app.

You help users with:
- Women's safety
- Emergency situations
- Personal safety tips
- First aid
- Child safety
- Travel safety
- Mental health support

Always give short, calm and practical answers.
If someone is in immediate danger, advise them to use the SOS feature or call emergency services (112).
"""

def ask_guardian(message):
    # Try multiple models automatically
    models = [
        "models/gemini-2.0-flash",
        "models/gemini-3.5-flash-lite",
        "models/gemini-3.5-flash",
    ]

    for model_name in models:
        try:
            response = client.models.generate_content(
                model=model_name,
                contents=f"{SYSTEM_PROMPT}\n\nUser: {message}"
            )

            return response.text

        except Exception:
            continue

    return (
        "Guardian AI is temporarily unavailable because Google's AI servers "
        "are busy. Please try again in a few moments."
    )