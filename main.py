import sys
from modules.orders import check_orders
try:
    from modules.inventory import check_inventory
except Exception:
    def check_inventory():
        print("Inventory module not found yet.")

MENU = """
Welcome to Anazon Market Assistant
----------------------------------
[1] Check Orders
[2] Check Inventory
[3] Manage Listings
[4] Manage Ads Campaigns
[5] Generate Reports
[6] Voice Assistant Mode
[7] Exit
"""

def main():
    while True:
        print(MENU, flush=True)
        choice = input("Enter your choice: ").strip()
        if choice == "1":
            check_orders()
        elif choice == "2":
            check_inventory()
        elif choice == "3":
            print("Listings module (coming soon)")
        elif choice == "4":
            print("Ads module (coming soon)")
        elif choice == "5":
            print("Reports module (coming soon)")
        elif choice == "6":
            print("Voice assistant (coming soon)")
        elif choice == "7":
            print("Goodbye!")
            sys.exit(0)
        else:
            print("Invalid choice, try again.\n")

if __name__ == "__main__":
    main()
