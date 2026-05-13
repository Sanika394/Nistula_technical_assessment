from .schemas import QueryType


def calculate_confidence(query_type: QueryType, message: str) -> float:
    text = message.lower()

    base_scores = {
        "pre_sales_availability": 0.95,
        "pre_sales_pricing": 0.93,
        "post_sales_checkin": 0.94,
        "special_request": 0.88,
        "general_enquiry": 0.86,
        "complaint": 0.45,
    }

    score = base_scores[query_type]

    # Reduce confidence for vague or multi-question messages
    if text.count("?") > 2:
        score -= 0.05

    if len(text) > 300:
        score -= 0.03

    return max(0.0, min(1.0, round(score, 2)))



def determine_action(query_type: QueryType, confidence: float) -> str:
    if query_type == "complaint":
        return "escalate"

    if confidence > 0.85:
        return "auto_send"
    elif confidence >= 0.60:
        return "agent_review"
    else:
        return "escalate"