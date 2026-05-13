import os
from anthropic import Anthropic

from .prompts import SYSTEM_PROMPT

MODEL = os.getenv("CLAUDE_MODEL", "claude-sonnet-4-20250514")
API_KEY = os.getenv("ANTHROPIC_API_KEY")


def draft_reply(guest_name: str, message: str, query_type: str) -> str:
    try:
        client = Anthropic(api_key=API_KEY)

        prompt = f"""
Guest Name: {guest_name}
Query Type: {query_type}
Guest Message: {message}

Draft a response addressed to the guest.
"""

        response = client.messages.create(
            model=MODEL,
            max_tokens=300,
            system=SYSTEM_PROMPT,
            messages=[
                {
                    "role": "user",
                    "content": prompt,
                }
            ],
        )

        return response.content[0].text.strip()

    except Exception:
        return (
            f"Hi {guest_name}! Thank you for your message. "
            "Our team is reviewing your request and will get back to you shortly."
        )