# app/templates.py
from app.config import GITHUB_URL, LINKEDIN_URL, PHONE_NUMBER, SENDER_NAME, DEGREE, SENDER_EMAIL

# --------------------
# Base email template
# --------------------

GENERAL_EMAIL = """I hope this email finds you well. I am writing to inquire about any current or upcoming openings aligned with my profile and interests in AI/ML, data-focused, or backend development roles.

I am a postgraduate (MCA) with a strong foundation in computer science and hands-on experience in Python, machine learning, backend development, and web technologies. My core skills include Python, SQL, Flask, Django, data analysis, and building and deploying data-driven applications. Through internships and projects, I have worked on backend APIs, machine learning models, and end-to-end web applications, gaining practical exposure to real-world systems.

I am highly motivated, quick to learn, and eager to contribute to a challenging technical environment. I am available to join immediately and would welcome the opportunity to discuss how my skills can add value to your team.

Please find my resume attached for your review. Thank you for your time and consideration.

Warm regards,
{name}
{email}
{phone_number}
GitHub: {github_url}
LinkedIn: {linkedin_url}
"""

BASE_EMAIL_TEMPLATE = """
Dear Hiring Team,

I am writing to express my interest in opportunities aligned with my background and skills.

{role_paragraph}

I hold a {degree} and am available to join at the earliest.

Please find my resume attached for your review.

Warm regards,
{name}
{email}
{phone_number}
GitHub: {github_url}
LinkedIn: {linkedin_url}
"""

# --------------------
# Role-specific content
# --------------------
ROLE_PARAGRAPHS = {
    "backend": (
        "I have hands-on experience in backend development using Python, Flask, and Django, "
        "working with REST APIs, SQL databases, and deployment workflows. "
        "I have built and tested backend systems with a focus on reliability, data handling, and performance."
    ),

    "ml": (
        "I have practical experience in machine learning and data analysis using Python, "
        "TensorFlow, Pandas, and Scikit-learn. "
        "My work includes building, evaluating, and deploying ML models for real-world applications."
    ),

    "web": (
        "I have experience developing responsive web applications using HTML, CSS, JavaScript, "
        "along with backend frameworks like Flask and Django. "
        "I focus on clean UI, usability, and seamless interaction between frontend and backend systems."
    ),

    "it": (
        "I have experience supporting and managing web-based systems, handling user data, "
        "content updates, backend workflows, and coordinating technical fixes "
        "to ensure smooth and secure digital platform operations."
    ),
}

# --------------------
# Template builder
# --------------------
def build_email_body(role: str) -> str:
    """
    Returns a complete email body based on selected role.
    """
    role = role.lower()
    
    if role=="general":
        return GENERAL_EMAIL.format(
            github_url=GITHUB_URL,
            name=SENDER_NAME,
            email=SENDER_EMAIL,
            phone_number=PHONE_NUMBER,
            linkedin_url=LINKEDIN_URL
        )

    if role not in ROLE_PARAGRAPHS:
        raise ValueError(f"Invalid role: {role}")

    return BASE_EMAIL_TEMPLATE.format(
        role_paragraph=ROLE_PARAGRAPHS[role],
        github_url=GITHUB_URL,
        degree=DEGREE,
        name=SENDER_NAME,
        email=SENDER_EMAIL,
        phone_number=PHONE_NUMBER,
        linkedin_url=LINKEDIN_URL
    )


if __name__ == "__main__":
    print(build_email_body("it"))
