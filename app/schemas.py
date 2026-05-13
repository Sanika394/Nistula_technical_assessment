from datetime import datetime
from typing import Literal
from uuid import UUID

from pydantic import BaseModel


SourceType = Literal[
    "whatsapp",
    "booking_com",
    "airbnb",
    "instagram",
    "direct",
]


QueryType = Literal[
    "pre_sales_availability",
    "pre_sales_pricing",
    "post_sales_checkin",
    "special_request",
    "complaint",
    "general_enquiry",
]


ActionType = Literal[
    "auto_send",
    "agent_review",
    "escalate",
]


class IncomingWebhook(BaseModel):
    source: SourceType
    guest_name: str
    message: str
    timestamp: datetime
    booking_ref: str
    property_id: str


class UnifiedMessage(BaseModel):
    message_id: UUID
    source: SourceType
    guest_name: str
    message_text: str
    timestamp: datetime
    booking_ref: str
    property_id: str
    query_type: QueryType


class WebhookResponse(BaseModel):
    message_id: UUID
    query_type: QueryType
    drafted_reply: str
    confidence_score: float
    action: ActionType