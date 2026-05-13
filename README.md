# Nistula Technical Assessment

This repository contains my solution for the Nistula Life technical assessment.

## Overview

The application is a FastAPI-based backend service that:

1. Receives guest messages from multiple channels via a webhook.
2. Normalizes them into a unified schema.
3. Classifies the guest query type.
4. Sends the message and property context to Claude.
5. Returns a drafted reply with a confidence score and recommended action.

---

## Technology Stack

- Python 3.12
- FastAPI
- Anthropic Claude API
- Pydantic
- PostgreSQL (schema design only)

---

## Project Structure

```text
nistula-technical-assessment/
├── app/
│   ├── main.py
│   ├── schemas.py
│   ├── classifier.py
│   ├── confidence.py
│   ├── prompts.py
│   └── claude_client.py
├── tests/
│   └── sample_requests.json
├── .env.example
├── .gitignore
├── requirements.txt
├── schema.sql
├── thinking.md
└── README.md



Setup Instructions
1. Create Virtual Environment
py -3.12 -m venv venv
venv\Scripts\activate
2. Install Dependencies
pip install -r requirements.txt
3. Configure Environment Variables

Create a .env file using .env.example.

ANTHROPIC_API_KEY=your_api_key_here
CLAUDE_MODEL=claude-sonnet-4-20250514
4. Run the Application
uvicorn app.main:app --reload
5. Open API Documentation

Visit:

http://127.0.0.1:8000/docs

API Endpoint
POST /webhook/message

Accepts inbound guest messages and returns:

message_id
query_type
drafted_reply
confidence_score
action
Example Request
{
  "source": "whatsapp",
  "guest_name": "Rahul Sharma",
  "message": "Is the villa available from April 20 to 24? What is the rate for 2 adults?",
  "timestamp": "2026-05-05T10:30:00Z",
  "booking_ref": "NIS-2024-0891",
  "property_id": "villa-b1"
}