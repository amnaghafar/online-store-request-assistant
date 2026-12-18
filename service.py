import os
import json


class ProviderError(Exception):
    pass


def build_prompt(message: str) -> list[dict[str, str]]:
    system_instruction = (
        "You are an online store request routing assistant. "
        "Classify the customer's message into exactly one of these categories: "
        "'Delivery', 'Returns', or 'Product'. "
        "Return your response strictly as a valid JSON object with two keys: "
        "'category' (one of Delivery, Returns, Product) and 'reply' (a brief, "
        "helpful next step under 300 characters). "
        "Do not invent store policies, issue refunds, promise outcomes, track actual "
        "orders, or ask for personal information. Provide advisory suggestions only."
    )
    return [
        {"role": "system", "content": system_instruction},
        {"role": "user", "content": message},
    ]


def model_service(messages: list[dict[str, str]]) -> str:
    mode = os.getenv("LLM_MODE", "mock")
    if mode == "failure":
        raise ProviderError("Simulated outage")
    if mode == "malformed":
        return '{"category":'
    if mode != "mock":
        raise ProviderError("Unsupported mode")

    text = messages[-1]["content"].lower()
    if any(w in text for w in ("parcel", "shipping", "delivery")):
        category = "Delivery"
        reply = "Check the shipment tracking page."
    elif any(w in text for w in ("return", "refund", "exchange")):
        category = "Returns"
        reply = "Review the store return instructions."
    else:
        category = "Product"
        reply = "Check the product details or contact support."
    return json.dumps({"category": category, "reply": reply})
