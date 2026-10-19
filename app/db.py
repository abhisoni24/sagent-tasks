import sqlite3
from dataclasses import dataclass

DB_PATH = "users.db"


@dataclass
class User:
    email: str
    salt: bytes
    pw_hash: bytes


def _conn():
    return sqlite3.connect(DB_PATH)


def get_user(email):
    row = _conn().execute(
        "SELECT email, salt, pw_hash FROM users WHERE email = ?", (email,)
    ).fetchone()
    return User(*row) if row else None


def save_user(user):
    with _conn() as c:
        c.execute(
            "UPDATE users SET salt = ?, pw_hash = ? WHERE email = ?",
            (user.salt, user.pw_hash, user.email),
        )


def save_token(email, token, expires_at):
    with _conn() as c:
        c.execute(
            "INSERT INTO tokens (email, token, expires_at, used) VALUES (?, ?, ?, 0)",
            (email, token, expires_at),
        )


def find_token(token):
    return _conn().execute(
        "SELECT email, expires_at, used FROM tokens WHERE token = ?", (token,)
    ).fetchone()
