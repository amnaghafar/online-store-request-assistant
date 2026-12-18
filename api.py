from fastapi import FastAPI, HTTPException
from pydantic import ValidationError
from schemas import StoreRequest, StoreResponse, validate_response
from service import build_prompt, model_service, ProviderError

app = FastAPI(title="Online Store Request Assistant")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/classify", response_model=StoreResponse)
def classify(data: StoreRequest):
    try:
        messages = build_prompt(data.message)
        raw_output = model_service(messages)
        return validate_response(raw_output)
    except ValidationError:
        raise HTTPException(502, "Invalid model response")
    except ProviderError:
        raise HTTPException(503, "Model service unavailable")
