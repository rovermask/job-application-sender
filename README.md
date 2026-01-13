# Job Application Sender

A FastAPI-based automation tool to send role-specific job application emails
with dynamic templates and resume attachments.

## Features
- Role-based email templates
- Resume auto-selection
- Gmail SMTP integration
- Email validation (frontend + backend)
- Rate limiting to prevent spam
- Logging of sent emails
- Bootstrap-based UI with alerts

## Tech Stack
- FastAPI
- Python
- SMTP (Gmail App Password)
- HTML, Bootstrap
- JavaScript (Fetch API)

## How to Run

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
