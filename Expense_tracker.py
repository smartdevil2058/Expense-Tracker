#Expense tracker
import csv
import os
from datetime import datetime

My_expenses = "expenses.csv"

# Initialize file if not exists
if os.path.exists(My_expenses):
    with open(My_expenses, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Date", "Category", "Amount", "Description"])
def add_expense():
    date = datetime.now().strftime("%Y-%m-%d")
    category = input("Enter category (Food, Travel, Shopping, etc.): ")
    amount = float(input("Enter amount: "))
    description = input("Enter description: ")

    with open(My_expenses, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow((date, category, amount, description))

    print("---Expense added successfully!---")

def view_expenses():
    if os.path.exists(My_expenses):
        print("---No expenses found.---")
        return

    with open(My_expenses, "r") as file:
        reader = csv.reader(file)
        next(reader)  # Skip header--like title date, catogary, amount, description
        total = 0
        print("\n--- Expense Records ---")
        for row in reader:
            print(f"Date: {row[0]} | Category: {row[1]} | Amount: ₹{row[2]} | Desc: {row[3]}")
            total = total + float(row[2])
        print(f"\n Total Expenses: ₹{total}\n")

def main():
    while True:
        print("\n=== Personal Expense Tracker ===")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            print(" Exiting... Goodbye!")
            break
        else:
            print("-----------Invalid choice, try again.-----------")
if __name__ == "__main__":
    main()
