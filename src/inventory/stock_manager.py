"""CI-SRC-02 | Inventory Stock & Copy/Print Tracking Module | v1.0.0"""

LOW_STOCK_THRESHOLD = 10

def is_low_stock(qty):
    return qty < LOW_STOCK_THRESHOLD

def get_all_items(db):
    return db.execute("SELECT * FROM items").fetchall()

def update_stock(db, item_id, change):
    db.execute("UPDATE items SET quantity = quantity + ? WHERE id = ?",
               (change, item_id))
    db.commit()

def record_print_job(db, item_id, pages, job_type="print"):
    """job_type: 'print' or 'copy'. Deducts paper stock."""
    db.execute("INSERT INTO print_jobs (item_id, pages, job_type) VALUES (?, ?, ?)",
               (item_id, pages, job_type))
    update_stock(db, item_id, -pages)
