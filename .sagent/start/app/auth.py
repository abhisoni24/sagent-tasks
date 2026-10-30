import hashlib, hmac, secrets
from app.db import get_user, save_user, find_token

def hash_pw(pw, salt):
    return hashlib.pbkdf2_hmac("sha256", pw.encode(), salt, 200_000)

def login(email, pw):
    user = get_user(email)
    if user is None:
        return False
    if not hmac.compare_digest(hash_pw(pw, user.salt), user.pw_hash):
        return False
    return True

def reset_password(token, new_pw):
    row = find_token(token)
    if row is None or row.used:
        return False
    user = get_user(row.email)
    user.salt = secrets.token_bytes(16)
    user.pw_hash = hash_pw(new_pw, user.salt)
    save_user(user)
    return True
