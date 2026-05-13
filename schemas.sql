-- Enable UUID generation (PostgreSQL extension)
CREATE EXTENSION IF NOT EXISTS pgcrypto;

-- =========================================================
-- Guests
-- One unified guest profile across all booking channels.
-- =========================================================
CREATE TABLE guests (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    full_name VARCHAR(255) NOT NULL,
    email VARCHAR(255),
    phone VARCHAR(50),
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

-- =========================================================
-- Reservations
-- Stores booking information linked to a guest.
-- =========================================================
CREATE TABLE reservations (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    booking_ref VARCHAR(100) NOT NULL UNIQUE,
    guest_id UUID NOT NULL REFERENCES guests(id),
    property_id VARCHAR(100) NOT NULL,
    check_in DATE,
    check_out DATE,
    status VARCHAR(50),
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

-- =========================================================
-- Conversations
-- Represents a conversation thread for a guest and reservation.
-- =========================================================
CREATE TABLE conversations (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    guest_id UUID NOT NULL REFERENCES guests(id),
    reservation_id UUID REFERENCES reservations(id),
    source VARCHAR(50) NOT NULL,
    status VARCHAR(50) NOT NULL DEFAULT 'open',
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

-- =========================================================
-- Messages
-- Stores all inbound and outbound messages across channels.
-- =========================================================
CREATE TABLE messages (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    conversation_id UUID NOT NULL REFERENCES conversations(id),

    -- inbound or outbound
    direction VARCHAR(10) NOT NULL
        CHECK (direction IN ('inbound', 'outbound')),

    -- whatsapp, airbnb, booking_com, etc.
    source VARCHAR(50) NOT NULL,

    message_text TEXT NOT NULL,

    -- Classification result for inbound messages
    query_type VARCHAR(50),

    -- AI confidence score (0.00 to 1.00)
    confidence_score NUMERIC(3,2),

    -- Message lifecycle flags
    ai_drafted BOOLEAN NOT NULL DEFAULT FALSE,
    agent_edited BOOLEAN NOT NULL DEFAULT FALSE,
    auto_sent BOOLEAN NOT NULL DEFAULT FALSE,

    -- guest, ai, agent, system
    sender_type VARCHAR(20) NOT NULL DEFAULT 'guest',

    sent_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

-- =========================================================
-- AI Generations
-- Stores every AI draft for auditing and prompt/model tracking.
-- =========================================================
CREATE TABLE ai_generations (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    message_id UUID NOT NULL REFERENCES messages(id),

    model_name VARCHAR(100) NOT NULL,
    prompt_version VARCHAR(50),

    generated_text TEXT NOT NULL,
    confidence_score NUMERIC(3,2) NOT NULL,
    action VARCHAR(20) NOT NULL,

    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

-- =========================================================
-- Indexes
-- Improve lookup performance.
-- =========================================================
CREATE INDEX idx_messages_conversation_id
    ON messages(conversation_id);

CREATE INDEX idx_messages_query_type
    ON messages(query_type);

CREATE INDEX idx_conversations_guest_id
    ON conversations(guest_id);

CREATE INDEX idx_reservations_guest_id
    ON reservations(guest_id);