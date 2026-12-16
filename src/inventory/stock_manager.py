"""CI-SRC-02 | Inventory Stock & Copy/Print Tracking Module | v1.1.0 (CR-003)"""
import time
from collections import OrderedDict

LOW_STOCK_THRESHOLD = 10

# CR-003: In-memory LRU read cache settings (match config/app_config.yaml)
CACHE_MAX_ITEMS = 5000
CACHE_TTL_SECONDS = 300
_stock_cache = OrderedDict()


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


# [CR-003 Implementation: Query Cache Optimization]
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
