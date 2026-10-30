import secrets, time
from app.db import save_token
from app.mailer import send_mail

RESET_TTL = 30 * 60

def start_reset(email):
    token = secrets.token_urlsafe(32)
    save_token(email, token, expires_at=time.time() + RESET_TTL)
    link = f"https://example.com/reset?token={token}"
    send_mail(email, "Reset your password", f"Open this link: {link}")
