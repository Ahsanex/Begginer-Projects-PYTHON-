import os
import json

# Always save JSON next to this script
base_dir = os.path.dirname(__file__)
json_file = os.path.join(base_dir, "expenses.json")

# Load existing data or start fresh
def load_expenses():
    if os.path.exists(json_file):
        with open(json_file, "r") as f:
            return json.load(f)
    return {"daily_log": [], "categories": {}}

def save_expenses(data):
    with open(json_file, "w") as f:
        json.dump(data, f, indent=4)

def add_expense(amount, category):
    data = load_expenses()
    # Add to daily log (list)
    data["daily_log"].append({"amount": amount, "category": category})
    # Update category totals (dictionary)
    data["categories"][category] = data["categories"].get(category, 0) + amount
    save_expenses(data)
    print(f"Added ₹{amount} to {category}.")

def show_log():
    data = load_expenses()
    print("\n--- Daily Log ---")
    for entry in data["daily_log"]:
        print(f"{entry['category']}: ₹{entry['amount']}")

def show_summary():
    data = load_expenses()
    print("\n--- Category Summary ---")
    for cat, total in data["categories"].items():
        print(f"{cat}: ₹{total}")

def main():
    while True:
        print("\n--- Expense Tracker Menu ---")
        print("1. Add Expense")
        print("2. Show Daily Log")
        print("3. Show Category Summary")
        print("0. Exit")

        choice = input("Enter choice: ")

        if choice == "0":
            print("Goodbye!")
            break
        elif choice == "1":
            try:
                amount = float(input("Enter amount: "))
                category = input("Enter category: ")
                add_expense(amount, category)
            except ValueError:
                print("Please enter a valid number.")
        elif choice == "2":
            show_log()
        elif choice == "3":
            show_summary()
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
