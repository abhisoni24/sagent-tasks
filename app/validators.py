import re

def valid_username(name):
    return 3 <= len(name) <= 20 and name.isalnum()
