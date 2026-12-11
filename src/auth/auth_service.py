import hashlib

USERS = {"admin": hashlib.sha256(b"admin123").hexdigest()}

def login(username, password):
    stored = USERS.get(username)
    # BUG (to be fixed in CR-001): compares hash to plain password
    return stored == password
