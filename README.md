# DPDP Shield
A privacy layer for LLM apps that masks Indian personal data before it reaches the model.

## Features
- Masks Aadhaar, PAN, UPI IDs and phone numbers (English and Hinglish)
- Restores the original values in the reply
- Checks consent and keeps an audit log without raw PII
- Erasure endpoint that withdraws consent and respects one-year log retention

## Run
    python -m venv .venv
    .venv\Scripts\activate
    pip install -r requirements.txt
    uvicorn app.main:app --reload

Open http://127.0.0.1:8000/docs. Run tests with `python -m pytest`.

## Limitations
- Uses a fake LLM for now
- Does not detect names, addresses or numbers written as words
- No authentication
- Old logs are only purged when erasure is called