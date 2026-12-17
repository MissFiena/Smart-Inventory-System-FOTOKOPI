from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent


# ---------------------------------------------------------------------------
# Part A -- Repository / configuration item audit
# ---------------------------------------------------------------------------

REQUIRED_FILES = [
    # Auth module
    "app/Http/Controllers/Auth/AuthenticatedSessionController.php",
    "app/Http/Requests/Auth/LoginRequest.php",
    "routes/auth.php",
    # Inventory module
    "app/Http/Controllers/ProductController.php",
    "app/Http/Controllers/TransactionController.php",
    "app/Models/Product.php",
    "app/Models/StockBatch.php",
    "app/Models/Transaction.php",
    # Roles / permissions
    "app/Http/Middleware/AdminMiddleware.php",
    # Database schema & seeders
    "database/seeders/DatabaseSeeder.php",
    "database/seeders/UserSeeder.php",
    "database/seeders/ProductSeeder.php",
    # Configuration
    ".env.example",
    "config/app.php",
    "config/auth.php",
    "routes/web.php",
]


@pytest.mark.parametrize("rel_path", REQUIRED_FILES)
def test_ci_file_exists(rel_path):
    """TC-A: every configuration item file is present in the repository."""
    assert (ROOT / rel_path).is_file(), f"Missing CI file: {rel_path}"


@pytest.mark.parametrize("table", ["users", "products", "transactions", "stock_batches"])
def test_migration_exists_for_table(table):
    """TC-A: a migration exists for each core table."""
    migrations = list((ROOT / "database" / "migrations").glob(f"*create_{table}_table.php"))
    assert migrations, f"No migration found for table '{table}'"


# ---------------------------------------------------------------------------
# Part B -- Business-rule tests (reference model of the requirements)
# ---------------------------------------------------------------------------

class AuthService:
    def __init__(self):
        self._users = {"admin": "admin123", "staff": "staff123"}
        self.session = None

    def login(self, username, password):
        if self._users.get(username) == password:
            self.session = username
            return True
        return False

    def logout(self):
        self.session = None


class StockManager:
    LOW_STOCK_THRESHOLD = 10

    def __init__(self):
        self.stock = {}

    def add_stock(self, item, qty):
        if qty <= 0:
            raise ValueError("Quantity must be positive")
        self.stock[item] = self.stock.get(item, 0) + qty

    def deduct_stock(self, item, qty):
        if qty > self.stock.get(item, 0):
            raise ValueError("Insufficient stock")
        self.stock[item] -= qty

    def is_low_stock(self, item):
        return self.stock.get(item, 0) < self.LOW_STOCK_THRESHOLD


ROLES = {
    "admin": {"view_item", "add_item", "edit_item", "delete_item", "view_report"},
    "staff": {"view_item", "record_transaction"},
}


# --- Auth ---

def test_login_success():
    auth = AuthService()
    assert auth.login("admin", "admin123") is True
    assert auth.session == "admin"


def test_login_wrong_password():
    auth = AuthService()
    assert auth.login("admin", "wrong") is False
    assert auth.session is None


def test_login_unknown_user():
    assert AuthService().login("ghost", "x") is False


def test_logout_clears_session():
    auth = AuthService()
    auth.login("staff", "staff123")
    auth.logout()
    assert auth.session is None


# --- Inventory ---

def test_add_stock():
    sm = StockManager()
    sm.add_stock("A4_PAPER", 50)
    assert sm.stock["A4_PAPER"] == 50


def test_add_stock_rejects_zero_or_negative():
    with pytest.raises(ValueError):
        StockManager().add_stock("A4_PAPER", 0)


def test_deduct_stock_on_print_job():
    sm = StockManager()
    sm.add_stock("A4_PAPER", 50)
    sm.deduct_stock("A4_PAPER", 20)
    assert sm.stock["A4_PAPER"] == 30


def test_stock_cannot_go_negative():
    sm = StockManager()
    sm.add_stock("TONER", 2)
    with pytest.raises(ValueError):
        sm.deduct_stock("TONER", 5)


def test_low_stock_alert():
    sm = StockManager()
    sm.add_stock("A4_PAPER", 5)
    assert sm.is_low_stock("A4_PAPER") is True


# --- Roles ---

def test_admin_can_delete_item():
    assert "delete_item" in ROLES["admin"]


def test_staff_cannot_delete_item():
    assert "delete_item" not in ROLES["staff"]


def test_staff_can_record_transaction():
    assert "record_transaction" in ROLES["staff"]


# ---------------------------------------------------------------------------
# Part C -- Change Request regression tests (v1.1.0)
# ---------------------------------------------------------------------------

def test_cr001_authentication_whitespace_and_casing():
    """CR-001: login succeeds despite whitespace and non-standard casing."""
    from src.auth.auth_service import authenticate_user

    result = authenticate_user("  Counter_Staff  ", "Fotokopi2024$")
    assert result["authenticated"] is True
    assert result["role"] == "OPERATOR"
    assert result["version"] == "1.0.1"


def test_cr001_authentication_invalid_password():
    """CR-001: rejects invalid passwords cleanly."""
    from src.auth.auth_service import authenticate_user

    result = authenticate_user("counter_staff", "WrongPassword999")
    assert result["authenticated"] is False
    assert "Invalid username" in result["error"]


def test_cr002_generate_pdf_inventory_report():
    """CR-002: generates structured A4 PDF inventory summary metadata."""
    from src.inventory.stock_manager import StockManager

    result = StockManager().generate_pdf_inventory_report("daily_audit_2026.pdf")
    assert result["status"] == "SUCCESS"
    assert result["format"] == "PDF-A4"
    assert "daily_audit_2026.pdf" in result["file_generated"]


def test_cr002_generate_receipt_qr():
    """CR-002: encodes transaction metadata into standardized QR payload."""
    from src.inventory.stock_manager import StockManager

    qr_output = StockManager().generate_receipt_qr("TX-2026-001", 45.50)
    assert qr_output.startswith("QR-ENCODED://")
    assert "TX-2026-001" in qr_output
    assert "45.5" in qr_output


def _cr003_db():
    import sqlite3
    db = sqlite3.connect(":memory:")
    db.executescript((ROOT / "db" / "schema_fotokopi.sql").read_text())
    return db


def test_cr003_schema_has_composite_indexes():
    """CR-003: schema creates the composite indexes."""
    db = _cr003_db()
    names = {r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='index'")}
    assert "idx_items_category_quantity" in names
    assert "idx_print_jobs_item_created" in names


def test_cr003_cached_lookup_returns_same_row():
    """CR-003: second lookup is served from the cache."""
    from src.inventory import stock_manager as sm

    sm._stock_cache.clear()
    db = _cr003_db()
    first = sm.query_stock_by_id(db, 1)
    assert 1 in sm._stock_cache
    assert sm.query_stock_by_id(db, 1) == first


def test_cr003_cache_invalidated_on_stock_update():
    """CR-003: updating stock clears the cached entry (no stale counts)."""
    from src.inventory import stock_manager as sm

    sm._stock_cache.clear()
    db = _cr003_db()
    before = sm.query_stock_by_id(db, 1)
    sm.record_print_job(db, 1, 20)
    assert 1 not in sm._stock_cache
    after = sm.query_stock_by_id(db, 1)
    assert after[3] == before[3] - 20
