from .schemas import QueryType


def classify_query(message: str) -> QueryType:
    text = message.lower()

    # Complaint keywords
    complaint_keywords = [
        "not working",
        "unacceptable",
        "refund",
        "not happy",
        "broken",
        "issue",
        "problem",
        "complaint",
    ]
    if any(k in text for k in complaint_keywords):
        return "complaint"

    # Availability
    availability_keywords = ["available", "availability", "vacant"]
    if any(k in text for k in availability_keywords):
        return "pre_sales_availability"

    # Pricing
    pricing_keywords = ["rate", "price", "pricing", "cost", "tariff"]
    if any(k in text for k in pricing_keywords):
        return "pre_sales_pricing"

    # Check-in related
    checkin_keywords = ["check in", "check-in", "wifi", "password", "check out"]
    if any(k in text for k in checkin_keywords):
        return "post_sales_checkin"

    # Special requests
    special_keywords = ["early check", "airport transfer", "chef", "pickup"]
    if any(k in text for k in special_keywords):
        return "special_request"

    return "general_enquiry"