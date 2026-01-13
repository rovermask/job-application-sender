# app/config.py
import os
from dotenv import load_dotenv

load_dotenv()

SMTP_USERNAME = os.getenv("SMTP_USERNAME")
SMTP_PASSWORD = os.getenv("SMTP_PASSWORD")
SMTP_SERVER = os.getenv("SMTP_SERVER")
SMTP_PORT = os.getenv("SMTP_PORT")

SENDER_NAME = os.getenv("SENDER_NAME")
SENDER_EMAIL = os.getenv("SENDER_EMAIL")
PHONE_NUMBER = os.getenv("PHONE_NUMBER")

DEGREE = os.getenv("DEGREE")
AVAILABLE_ROLES = os.getenv("AVAILABLE_ROLES")

GITHUB_URL = os.getenv("GITHUB_URL")
LINKEDIN_URL = os.getenv("LINKEDIN_URL")