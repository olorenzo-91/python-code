"""
💰 Personal Finance Tracker
============================
A beginner-friendly Python project to track income and expenses.

Concepts covered:
- Functions
- Lists and dictionaries
- File I/O with JSON
- User input and validation
- String formatting
- Loops and conditionals
"""

import json
import os
from datetime import datetime


# ─────────────────────────────────────────────
#  CONSTANTS
# ─────────────────────────────────────────────

DATA_FILE = "transactions.json"

CATEGORIES = [
    "Food",
    "Transport",
    "Housing",
    "Entertainment",
    "Health",
    "Salary",
    "Freelance",
    "Other",
]


# ─────────────────────────────────────────────
#  DATA FUNCTIONS
# ─────────────────────────────────────────────

def load_transactions():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as file:
            return json.load(file)
    return []


def save_transactions(transactions):
    with open(DATA_FILE, "w") as file:
        json.dump(transactions, file, indent=2)
    print("✅ Data saved successfully!")


# ─────────────────────────────────────────────
#  TRANSACTION FUNCTIONS
# ─────────────────────────────────────────────

def add_transaction(transactions):
    print("\n─── Add New Transaction ───")

    while True:
        t_type = input("Type (income / expense): ").strip().lower()
        if t_type in ("income", "expense"):
            break
        print("❌ Please enter 'income' or 'expense'.")

    while True:
        try:
            amount = float(input("Amount (€): ").strip())
            if amount <= 0:
                print("❌ Amount must be greater than 0.")
                continue
            break
        except ValueError:
            print("❌ Please enter a valid number (e.g. 42.50).")

    print("\nCategories:")
    for i, cat in enumerate(CATEGORIES, start=1):
        print(f"  {i}. {cat}")

    while True:
        try:
            choice = int(input("Choose a category number: "))
            if 1 <= choice <= len(CATEGORIES):
                category = CATEGORIES[choice - 1]
                break
            print(f"❌ Please enter a number between 1 and {len(CATEGORIES)}.")
        except ValueError:
            print("❌ Please enter a valid number.")

    description = input("Description (optional, press Enter to skip): ").strip()

    transaction = {
        "type": t_type,
        "amount": amount,
        "category": category,
        "description": description,
        "date": datetime.now().strftime("%Y-%m-%d %H:%M"),
    }

    transactions.append(transaction)
    save_transactions(transactions)
    print(f"\n✅ Added {t_type}: €{amount:.2f} [{category}]")


def view_transactions(transactions):
    if not transactions:
        print("\n📭 No transactions yet. Add one first!")
        return

    print("\n─── All Transactions ───")
    print(f"{'#':<4} {'Date':<17} {'Type':<9} {'Amount':>8}  {'Category':<15} {'Description'}")
    print("─" * 70)

    for i, t in enumerate(transactions, start=1):
        sign = "+" if t["type"] == "income" else "-"
        amount_str = f"{sign}€{t['amount']:.2f}"
        desc = t["description"] if t["description"] else "—"
        print(f"{i:<4} {t['date']:<17} {t['type']:<9} {amount_str:>9}  {t['category']:<15} {desc}")


def show_summary(transactions):
    if not transactions:
        print("\n📭 No data to summarize yet.")
        return

    total_income = sum(t["amount"] for t in transactions if t["type"] == "income")
    total_expense = sum(t["amount"] for t in transactions if t["type"] == "expense")
    balance = total_income - total_expense

    print("\n─── Summary ───")
    print(f"  💚 Total Income:   €{total_income:>10.2f}")
    print(f"  ❤️  Total Expenses: €{total_expense:>10.2f}")
    print("  " + "─" * 28)

    balance_emoji = "🏦" if balance >= 0 else "⚠️ "
    print(f"  {balance_emoji} Balance:       €{balance:>10.2f}")

    print("\n  Expenses by category:")
    expense_by_category = {}
    for t in transactions:
        if t["type"] == "expense":
            cat = t["category"]
            expense_by_category[cat] = expense_by_category.get(cat, 0) + t["amount"]

    if expense_by_category:
        for cat, total in sorted(expense_by_category.items(), key=lambda x: x[1], reverse=True):
            bar = "█" * int(total / max(expense_by_category.values()) * 20)
            print(f"    {cat:<15} {bar:<20} €{total:.2f}")
    else:
        print("    No expenses recorded.")


def delete_transaction(transactions):
    if not transactions:
        print("\n📭 No transactions to delete.")
        return

    view_transactions(transactions)

    while True:
        try:
            choice = int(input("\nEnter the # of the transaction to delete (0 to cancel): "))
            if choice == 0:
                return
            if 1 <= choice <= len(transactions):
                removed = transactions.pop(choice - 1)
                save_transactions(transactions)
                print(f"🗑️  Deleted: {removed['type']} €{removed['amount']:.2f} [{removed['category']}]")
                return
            print(f"❌ Please enter a number between 1 and {len(transactions)}.")
        except ValueError:
            print("❌ Please enter a valid number.")


# ─────────────────────────────────────────────
#  MAIN MENU
# ─────────────────────────────────────────────

def print_menu():
    print("\n╔══════════════════════════════╗")
    print("║   💰 Personal Finance Tracker  ║")
    print("╠══════════════════════════════╣")
    print("║  1. Add transaction           ║")
    print("║  2. View all transactions     ║")
    print("║  3. Show summary              ║")
    print("║  4. Delete a transaction      ║")
    print("║  5. Exit                      ║")
    print("╚══════════════════════════════╝")


def main():
    print("Welcome to your Personal Finance Tracker! 🎉")
    transactions = load_transactions()

    while True:
        print_menu()
        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            add_transaction(transactions)
        elif choice == "2":
            view_transactions(transactions)
        elif choice == "3":
            show_summary(transactions)
        elif choice == "4":
            delete_transaction(transactions)
        elif choice == "5":
            print("\n👋 Goodbye! Keep tracking your finances!")
            break
        else:
            print("❌ Invalid option. Please enter a number between 1 and 5.")


if __name__ == "__main__":
    main()

[
  {
    "type": "income",
    "amount": 2500.0,
    "category": "Salary",
    "description": "Monthly salary",
    "date": "2026-06-01 09:00"
  },
  {
    "type": "expense",
    "amount": 500.0,
    "category": "Housing",
    "description": "Rent",
    "date": "2026-06-01 10:00"
  },
  {
    "type": "expense",
    "amount": 200.0,
    "category": "Food",
    "description": "Groceries",
    "date": "2026-06-01 11:00"
  }
]

__pycache__/
*.pyc
venv/
.env/
.DS_Store
