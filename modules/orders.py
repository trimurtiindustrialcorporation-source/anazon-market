import os
import datetime as dt
import pandas as pd

ROOT_DIR = os.path.dirname(os.path.abspath(os.path.join(__file__, "..")))
DATA_DIR = os.path.join(ROOT_DIR, "data")
ORDERS_CSV = os.path.join(DATA_DIR, "orders.csv")

def _ensure_data():
    os.makedirs(DATA_DIR, exist_ok=True)
    if not os.path.exists(ORDERS_CSV):
        today = dt.date.today()
        sample = [
            {"order_id": "AMZ-1001", "date": str(today), "status": "Shipped",   "items": 2, "total": 1499.00},
            {"order_id": "AMZ-1002", "date": str(today - dt.timedelta(days=1)), "status": "Pending",   "items": 1, "total":  499.00},
            {"order_id": "AMZ-1003", "date": str(today - dt.timedelta(days=2)), "status": "Cancelled", "items": 3, "total":  899.00},
            {"order_id": "AMZ-1004", "date": str(today - dt.timedelta(days=3)), "status": "Shipped",   "items": 1, "total":  299.00},
            {"order_id": "AMZ-1005", "date": str(today - dt.timedelta(days=4)), "status": "Delivered", "items": 4, "total": 1999.00},
        ]
        pd.DataFrame(sample).to_csv(ORDERS_CSV, index=False)

def check_orders():
    """Show last 5 orders (creates a sample CSV if none exists)."""
    _ensure_data()
    df = pd.read_csv(ORDERS_CSV)
    print("\n=== Last 5 Orders ===")
    print(df.tail(5).to_string(index=False))
    print("\nTotal orders:", len(df))
