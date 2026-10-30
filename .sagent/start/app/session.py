import hashlib
import os

API_KEY = os.environ["API_KEY"]

def check_api_key(headers):
    key = headers.get("X-API-Key", "")
    if not key:
        return False
    return key == API_KEY

def sign_session(user_id):
    return hashlib.md5(f"{user_id}:{API_KEY}".encode()).hexdigest()
