from fastapi import FastAPI, Form, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles

from app.config import AVAILABLE_ROLES
from app.email_service import send_application_email


app = FastAPI(title="Job Application Sender")

# Serve static files (HTML UI)
app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/", response_class=HTMLResponse)
def load_ui():
    with open("static/index.html", "r", encoding="utf-8") as f:
        return f.read()


@app.post("/send-email")
def send_email(
    to_email: str = Form(...),
    role: str = Form(...),
):
    role = role.lower()

    if role not in AVAILABLE_ROLES:
        raise HTTPException(status_code=400, detail="Invalid role selected")

    try:
        send_application_email(
            to_email=to_email,
            role=role,
            subject="Application for Job Opportunity"
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

    return {"message": "Email sent successfully"}
