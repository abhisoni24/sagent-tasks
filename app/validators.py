import re

def valid_username(name):
    return 3 <= len(name) <= 20 and name.isalnum()

EMAIL_RE = re.compile(r"^[A-Za-z0-9]+@[A-Za-z0-9-]+\.[A-Za-z]{2,}$")

def valid_email(addr):
    return EMAIL_RE.match(addr) is not None

def valid_age(age):
    return 13 <= int(age) <= 120
