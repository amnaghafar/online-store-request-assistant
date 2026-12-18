# Online Store Request Assistant
**Live Demo:** [https://online-store-request-assistant.streamlit.app](https://online-store-request-assistant.streamlit.app)

## 1. Project Purpose & User Stories
This application routes fictional online store customer requests into **Delivery**, **Returns**, or **Product** categories and suggests a short, advisory next step.

- **Customer:** Wants their request categorized quickly with a useful next step.
- **Support Developer:** Wants predictable Pydantic validation and friendly HTTP error handling.
- **Tester:** Wants deterministic, reproducible test results without calling a live paid API.

## 2. Architecture
`Streamlit UI` -> `HTTP POST /classify` -> `FastAPI` -> `Prompt Builder (service.py)` -> `Model Service (service.py)` -> `Pydantic Validation (schemas.py)` -> `JSON Response` -> `Streamlit UI`

## 3. Setup & Installation
Requires Python 3.10+.

```powershell
cd store_assistant
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
