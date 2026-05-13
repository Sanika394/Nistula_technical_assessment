import os
from uuid import uuid4

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException

from .classifier import classify_query
from .claude_client import draft_reply
from .confidence import calculate_confidence, determine_action
from .schemas import IncomingWebhook, UnifiedMessage, WebhookResponse

load_dotenv()

app = FastAPI(title="Nistula Guest Message Handler")


@app.get("/")
def health_check():
    return {"status": "ok"}


@app.post("/webhook/message", response_model=WebhookResponse)
def handle_message(payload: IncomingWebhook):
    try:
        query_type = classify_query(payload.message)

        unified = UnifiedMessage(
            message_id=uuid4(),
            source=payload.source,
            guest_name=payload.guest_name,
            message_text=payload.message,
            timestamp=payload.timestamp,
            booking_ref=payload.booking_ref,
            property_id=payload.property_id,
            query_type=query_type,
        )

        reply = draft_reply(
            guest_name=unified.guest_name,
            message=unified.message_text,
            query_type=unified.query_type,
        )

        confidence = calculate_confidence(
            unified.query_type,
            unified.message_text,
        )

        action = determine_action(
            unified.query_type,
            confidence,
        )

        return WebhookResponse(
            message_id=unified.message_id,
            query_type=unified.query_type,
            drafted_reply=reply,
            confidence_score=confidence,
            action=action,
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))