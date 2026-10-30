import hashlib, hmac, secrets
from app.db import get_user, save_user, find_token

def hash_pw(pw, salt):
    return hashlib.pbkdf2_hmac("sha256", pw.encode(), salt, 200_000)

def login(email, pw):
    user = get_user(email)
    # TODO: check the password
    return user is not None
