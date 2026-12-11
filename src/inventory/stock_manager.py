LOW_STOCK_THRESHOLD = 10

def is_low_stock(qty):
    return qty < LOW_STOCK_THRESHOLD

def get_all_items(db):
    return db.execute("SELECT * FROM items").fetchall()
