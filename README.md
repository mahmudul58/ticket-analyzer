# QueueStorm Investigator API

## Setup Instructions

1. Clone this repository or copy the directory.
2. Ensure you have Python 3.10+ installed.
3. Create a virtual environment:
   - **Windows**: `python -m venv venv`
   - **Mac/Linux**: `python3 -m venv venv`
4. Activate the virtual environment:
   - **Windows**: `venv\Scripts\activate`
   - **Mac/Linux**: `source venv/bin/activate`
5. Install dependencies:
   - **Windows**: `pip install -r requirements.txt`
   - **Mac/Linux**: `pip3 install -r requirements.txt`
6. Run migrations:
   - **Windows**: `python manage.py migrate`
   - **Mac/Linux**: `python3 manage.py migrate`

## Configuration

- Copy `.env.example` to `.env` and fill in your values.
- Crucially, set `GEMINI_API_KEY` to your Google Gemini API key.
- The project defaults to PostgreSQL if `DB_NAME` is set, otherwise falls back to SQLite.

## Run Command

Start the Django development server: `python3 manage.py runserver`

The endpoints will be available at:
- **GET** `http://127.0.0.1:8000/health`
- **POST** `http://127.0.0.1:8000/analyze-ticket`

## Tech Stack

- **Framework**: Django REST Framework (DRF)
- **Database**: PostgreSQL (fallback to SQLite)
- **AI Integration**: Google Generative AI (Gemini) SDK
- **Data Validation**: Pydantic

## AI Approach

The service uses prompt engineering to feed the customer's complaint and recent transactions to the LLM. We utilize the LLM's structured output capability (by providing a JSON schema via Pydantic) to enforce that the LLM responds precisely in the required JSON shape. The model analyzes the transaction history to determine if the facts match the complaint (e.g., verifying `wrong_transfer`).

## Safety Logic

Safety is enforced through a two-layer approach:
- **Prompt Guardrails**: The LLM prompt includes explicit constraints:
  - NEVER ask for PIN/OTP/password.
  - NEVER confirm refunds unauthorized.
  - NEVER suggest third-party unverified contacts.
- **Post-Processing Overrides**: The Python backend parses the LLM output and scans the `customer_reply` field. If the case is a phishing attempt, the system ensures the reply is explicitly overwritten with a strong security warning advising the customer to NEVER share their PIN, OTP, or password with anyone. It also strictly monitors the action plan and reply for unauthorized refund commitments, safely neutralizing them and flagging the ticket for human review.

## MODELS

- **Model Used**: gemini-2.5-flash
- **Where it runs**: Google Cloud / Gemini API
- **Why it was chosen**: Chosen for its fast inference speed (crucial for a <30s timeout requirement), strong reasoning capabilities with JSON structures, and high free tier limit (1,500 requests/day), making it ideal and stable for high-volume support triaging tasks during the hackathon.

## Assumptions & Limitations

- Assumes the transaction history provided is comprehensive for the incident in question.
- The solution relies on standard English/Banglish support language. Very ambiguous cases default to human review.
- Requires internet access for outbound calls to the Gemini API.
