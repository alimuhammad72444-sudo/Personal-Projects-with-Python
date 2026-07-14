import json
import os
import datetime

FILE_PATH = os.path.join(os.path.dirname(__file__), 'expenses.json')

def initialize_file():
    if not os.path.exists(FILE_PATH) or os.path.getsize(FILE_PATH) == 0:
        with open(FILE_PATH, 'w') as f:
            json.dump([], f, indent=4)

def load_data():
    try:
        with open(FILE_PATH, 'r') as f:
            return json.load(f)
    except (json.JSONDecodeError, FileNotFoundError):
        return []

def add_expense():
    initialize_file()
    
    while True:
        item = input("Enter Item: ").strip()
        if item:
            break
        print("Item name cannot be empty.")

    while True:
        try:
            amount = float(input("Enter the amount: "))
            break
        except ValueError:
            print("Invalid input. Please enter a number for the amount.")

    category = input("Enter the category: ").strip()
    date = datetime.datetime.now().strftime("%Y-%m-%d")
    
    data = load_data()
    data.append({"item": item, "amount": amount, "category": category, "date": date})
    
    with open(FILE_PATH, 'w') as f:
        json.dump(data, f, indent=4)
        f.flush()
        os.fsync(f.fileno())
    print(f"Successfully added '{item}'.")

def view_expenses():
    data = load_data()
    count = 0
    for entry in data:
        print(f"Date: {entry['date']} | Item: {entry['item']} | Amount: {entry['amount']} | Category: {entry['category']}")
        count += float(entry['amount'])
    print("---------------------")
    print(f"GRAND TOTAL: {count}")

def delete_expense():
    data = load_data()
    if not data:
        print("No expenses to delete.")
        return

    for index, entry in enumerate(data):
        print(f"[{index}] {entry['item']} - {entry['amount']}")

    try:
        word = int(input("Enter the Index that you want to delete: "))
        if 0 <= word < len(data):
            removed = data.pop(word)
            with open(FILE_PATH, "w") as f:
                json.dump(data, f, indent=4)
            print(f"Removed '{removed['item']}' successfully.")
        else:
            print("Invalid ID!")
    except ValueError:
        print("Please enter a valid number.")

def filter_expenses():
    data = load_data()
    count = 0
    search = input("Enter the category to filter by: ").strip().title()
    
    print(f"\n--- ITEMS IN {search.upper()} ---")
    for entry in data:
        if search == entry['category'].strip().title():
            print(f"Item: {entry['item']} | Amount: {entry['amount']}")
            count += float(entry['amount'])
    print("---------------------")
    print(f"Total for {search}: {count}")

def main():
    initialize_file()
    while True:
        word = input("\nCommands: (A)dd, (V)iew, (D)elete, (F)ilter, (Q)uit: ").upper()
        if word == "Q":
            print("Goodbye!")
            break
        elif word == "A":
            add_expense()
        elif word == "V":
            view_expenses()
        elif word == "D":
            delete_expense()
        elif word == "F":
            filter_expenses()
        else:
            print("Invalid command.")

if __name__ == "__main__":
    main()
