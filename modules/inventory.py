import pandas as pd

def check_inventory():
    data = [
        {"sku": "SKU-RED-TS", "title": "T-Shirt Red",   "qty": 42},
        {"sku": "SKU-BLK-TS", "title": "T-Shirt Black", "qty": 15},
        {"sku": "SKU-BLU-MUG","title": "Mug Blue",      "qty": 120},
    ]
    df = pd.DataFrame(data)
    print("\n=== Inventory Snapshot ===")
    print(df.to_string(index=False))
