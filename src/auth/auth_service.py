"""
Smart Inventory System for Fotokopi
CI-SRC-01: Authentication Service Module
Version: 1.0.1 (Patched under CR-001)
"""

import hmac
import hashlib


def _hash_pw(plain_password: str, salt: str) -> str:
    """Computes salted SHA-256 hex digest."""
    return hashlib.sha256((plain_password + salt).encode("utf-8")).hexdigest()


# Mock user database for Fotokopi store accounts
USER_DB = {
    "ismail_pm": {
        "salt": "a9f8b2c1",
        "hashed_pw": _hash_pw("SecretAdmin123!", "a9f8b2c1"),
        "role": "CCB_CHAIR",
    },
    "miza_dev": {
        "salt": "f2e4d6c8",
        "hashed_pw": _hash_pw("DevPass456#", "f2e4d6c8"),
        "role": "LEAD_DEV",
    },
    "counter_staff": {
        "salt": "b7d9e1f3",
        "hashed_pw": _hash_pw("Fotokopi2024$", "b7d9e1f3"),
        "role": "OPERATOR",
    },
}


def verify_password(plain_password: str, salt: str, expected_hash: str) -> bool:
    """Computes SHA-256 with salt and verifies in constant time against stored hash."""
    computed_hash = _hash_pw(plain_password, salt)
    return hmac.compare_digest(computed_hash, expected_hash)


def authenticate_user(username_input: str, password_input: str) -> dict:
    """
    Authenticates system users.
    CR-001 Patch: Strips whitespace, forces lowercase normalization, and uses constant-time hash validation.
    """
    if not username_input or not password_input:
        return {"authenticated": False, "error": "Username and password cannot be empty."}

    # CR-001 Fix: Normalize username
    clean_username = username_input.strip().lower()

    if clean_username not in USER_DB:
        return {"authenticated": False, "error": "Invalid username or password."}

    user_record = USER_DB[clean_username]

    # CR-001 Fix: Secure hash verification
    if verify_password(password_input.strip(), user_record["salt"], user_record["hashed_pw"]):
        return {
            "authenticated": True,
            "username": clean_username,
            "role": user_record["role"],
            "version": "1.0.1",
        }

    return {"authenticated": False, "error": "Invalid username or password."}
