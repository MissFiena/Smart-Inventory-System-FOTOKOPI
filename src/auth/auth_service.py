"""CI-SRC-01 | User Authentication & Session Module | v1.0.0"""
import hashlib
import secrets
import time

SESSION_TIMEOUT = 1800  # 30 minutes
USERS = {
    "admin": hashlib.sha256(b"admin123").hexdigest(),
    "staff": hashlib.sha256(b"staff123").hexdigest(),
}
_sessions = {}

def login(username, password):
    stored = USERS.get(username)
    # BUG (fixed in CR-001): compares hash to plain password,
    # so valid passwords are rejected
    if stored == password:
        return create_session(username)
    return None

def create_session(username):
    token = secrets.token_hex(16)
    _sessions[token] = {"user": username, "time": time.time()}
    return token

def is_session_valid(token):
    s = _sessions.get(token)
    return s is not None and time.time() - s["time"] < SESSION_TIMEOUT

def logout(token):
    _sessions.pop(token, None)
