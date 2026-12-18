from typing import Annotated, Literal
from pydantic import BaseModel, StringConstraints


class StoreRequest(BaseModel):
    message: Annotated[
        str,
        StringConstraints(strip_whitespace=True, min_length=3, max_length=500),
    ]


class StoreResponse(BaseModel):
    category: Literal["Delivery", "Returns", "Product"]
    reply: Annotated[
        str,
        StringConstraints(strip_whitespace=True, min_length=1, max_length=300),
    ]


def validate_response(raw: str) -> StoreResponse:
    return StoreResponse.model_validate_json(raw)
