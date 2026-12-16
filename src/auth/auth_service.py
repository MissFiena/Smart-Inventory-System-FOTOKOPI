"""
Smart Inventory System for Fotokopi
CI-SRC-01: Authentication Service Module
Version: 1.0.1 (Patched under CR-001)
"""

import hmac
import hashlib

# Mock user database for Fotokopi store accounts
USER_DB = {
    "ismail_pm": {
        "salt": "a9f8b2c1",
        "hashed_pw": "c0e64cd3447990141680d28de55eb2b947ff1784be5e3ff0180dc698f1618a8b", # hash of 'SecretAdmin123!' + salt
        "role": "CCB_CHAIR"
    },
    "miza_dev": {
        "salt": "f2e4d6c8",
        "hashed_pw": "3e9b068adcf7d5c9535e656c12ad823a8e94fa07e4d88e7a08b31a243a85b9de", # hash of 'DevPass456#' + salt
        "role": "LEAD_DEV"
    },
    "counter_staff": {
        "salt": "b7d9e1f3",
        "hashed_pw": "7d9e4c3b6f2a10852e903f5a18c642b3198f45a76c09b2e816d54f893e1029c7", # hash of 'Fotokopi2024$' + salt
        "role": "OPERATOR"
    }
}

def verify_password(plain_password: str, salt: str, expected_hash: str) -> bool:
    """Computes SHA-256 with salt and verifies in constant time against stored hash."""
    combined = (plain_password + salt).encode('utf-8')
    computed_hash = hashlib.sha256(combined).hexdigest()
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
            "version": "1.0.1"
        }
    
    return {"authenticated": False, "error": "Invalid username or password."}
