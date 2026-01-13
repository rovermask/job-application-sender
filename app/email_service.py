import os
import smtplib
from email.message import EmailMessage

from app.config import (
    SMTP_SERVER,
    SMTP_PORT,
    SMTP_USERNAME,
    SMTP_PASSWORD,
    SENDER_NAME
)
from app.templates import build_email_body

RESUME_PATH = "resumes/resume_general.pdf"

def send_application_email(
    to_email: str,
    role: str,
    subject: str = "Application for Job Opportunity"
):
    """
    Sends a role-specific email with the appropriate resume attached.
    """

    role = role.lower()

    # Build email body
    email_body = build_email_body(role)

    # Create email
    msg = EmailMessage()
    msg["From"] = f"{SENDER_NAME} <{SMTP_USERNAME}>"
    msg["To"] = to_email
    msg["Subject"] = subject
    msg.set_content(email_body)

    # Attach resume
    resume_path = RESUME_PATH

    if not os.path.exists(resume_path):
        raise FileNotFoundError(f"Resume not found: {resume_path}")

    with open(resume_path, "rb") as f:
        resume_data = f.read()

    msg.add_attachment(
        resume_data,
        maintype="application",
        subtype="pdf",
        filename=os.path.basename(resume_path)
    )

    # Send email
    with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
        server.starttls()
        server.login(SMTP_USERNAME, SMTP_PASSWORD)
        server.send_message(msg)

    return True
