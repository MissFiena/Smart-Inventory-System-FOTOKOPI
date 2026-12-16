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
    
def test_cr002_generate_pdf_inventory_report():
    """Validates CR-002: generates structured A4 PDF inventory summary metadata."""
    from src.inventory.stock_manager import StockManager

    manager = StockManager()
    result = manager.generate_pdf_inventory_report("daily_audit_2026.pdf")
    assert result["status"] == "SUCCESS"
    assert result["format"] == "PDF-A4"
    assert "daily_audit_2026.pdf" in result["file_generated"]


def test_cr002_generate_receipt_qr():
    """Validates CR-002: encodes transaction metadata into standardized QR payload."""
    from src.inventory.stock_manager import StockManager

    manager = StockManager()
    qr_output = manager.generate_receipt_qr("TX-2026-001", 45.50)
    assert qr_output.startswith("QR-ENCODED://")
    assert "TX-2026-001" in qr_output
    assert "45.5" in qr_output
