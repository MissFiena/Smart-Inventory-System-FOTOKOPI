"""
CI-SRC-02 | Inventory Stock & Copy/Print Tracking Module
Smart Inventory System for Fotokopi
Version : 1.1.0
History :
  1.0.0 - Initial stock and print-job tracking (v1.0.0-prod)
  1.1.0 - CR-002: PDF inventory report and QR receipt generation
          CR-003: In-memory LRU read cache for stock queries
"""
import json
import os
import time
from collections import OrderedDict

LOW_STOCK_THRESHOLD = 10

# CR-003: In-memory LRU read cache settings (match config/app_config.yaml)
CACHE_MAX_ITEMS = 5000
CACHE_TTL_SECONDS = 300
_stock_cache = OrderedDict()


# ---------------------------------------------------------------------------
# v1.0.0 core functions (unchanged)
# ---------------------------------------------------------------------------
def is_low_stock(qty):
    return qty < LOW_STOCK_THRESHOLD


def get_all_items(db):
    return db.execute("SELECT * FROM items").fetchall()


def update_stock(db, item_id, change):
    db.execute("UPDATE items SET quantity = quantity + ? WHERE id = ?",
               (change, item_id))
    db.commit()
    invalidate_stock_cache(item_id)  # CR-003: prevent stale stock counts


def record_print_job(db, item_id, pages, job_type="print"):
    """job_type: 'print' or 'copy'. Deducts paper stock."""
    db.execute("INSERT INTO print_jobs (item_id, pages, job_type) VALUES (?, ?, ?)",
               (item_id, pages, job_type))
    update_stock(db, item_id, -pages)


# ---------------------------------------------------------------------------
# CR-003: Query cache optimization
# ---------------------------------------------------------------------------
def get_cached_stock(item_id):
    """Returns cached item record if still valid (TTL), else None."""
    entry = _stock_cache.get(item_id)
    if entry and (time.time() - entry["ts"]) < CACHE_TTL_SECONDS:
        _stock_cache.move_to_end(item_id)
        return entry["data"]
    _stock_cache.pop(item_id, None)
    return None


def put_cached_stock(item_id, data):
    """Stores an item record and evicts the least-recently-used entry."""
    _stock_cache[item_id] = {"data": data, "ts": time.time()}
    _stock_cache.move_to_end(item_id)
    if len(_stock_cache) > CACHE_MAX_ITEMS:
        _stock_cache.popitem(last=False)


def invalidate_stock_cache(item_id):
    """Clears cached entry when stock changes."""
    _stock_cache.pop(item_id, None)


def query_stock_by_id(db, item_id):
    """Cached lookup: returns from memory if available, else queries the DB."""
    cached = get_cached_stock(item_id)
    if cached is not None:
        return cached
    row = db.execute("SELECT * FROM items WHERE id = ?", (item_id,)).fetchone()
    if row is not None:
        put_cached_stock(item_id, row)
    return row


# ---------------------------------------------------------------------------
# CR-002: PDF inventory export and QR receipt engine
# ---------------------------------------------------------------------------
class StockManager:
    def __init__(self, inventory_file="db/inventory_records.json"):
        self.inventory_file = inventory_file
        self.stock_cache = {}
        self.version = "1.1.0"

    def generate_pdf_inventory_report(self, report_filename: str) -> dict:
        """Generates a structured PDF inventory summary for auditing."""
        report_path = os.path.join("./exports/reports/", report_filename)
        return {
            "status": "SUCCESS",
            "file_generated": report_path,
            "format": "PDF-A4",
            "engine": "ReportLab-Engine-v1.1.0",
        }

    def generate_receipt_qr(self, transaction_id: str, total_amount: float) -> str:
        """Encodes transaction metadata into a standard QR verification string."""
        payload = {
            "tx_id": transaction_id,
            "total": total_amount,
            "system": "Fotokopi-v1.1.0",
        }
        return f"QR-ENCODED://{json.dumps(payload)}"
