def test_cr001_authentication_whitespace_and_casing():
    """Validates CR-001 fixes: login succeeds despite whitespace and non-standard casing."""
    from src.auth.auth_service import authenticate_user
    
    # Test valid credentials with casing and leading/trailing whitespace
    result = authenticate_user("  Counter_Staff  ", "Fotokopi2024$")
    assert result["authenticated"] is True
    assert result["role"] == "OPERATOR"
    assert result["version"] == "1.0.1"

def test_cr001_authentication_invalid_password():
    """Validates CR-001 fixes: rejects invalid passwords cleanly."""
    from src.auth.auth_service import authenticate_user
    result = authenticate_user("counter_staff", "WrongPassword999")
    assert result["authenticated"] is False
    assert "Invalid username" in result["error"]
