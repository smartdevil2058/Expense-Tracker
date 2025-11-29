💸 Personal Expense Tracker – Mini Project

A simple Python-based console application that allows users to record and view their daily expenses easily. The project stores expense data in a CSV file so that the records remain saved even after the program is closed.

📌 Features

Add expenses with category, amount, and description

Automatically adds the current date

View all stored expenses in a neat format

Calculates and displays the total expenses

Stores all data permanently in expenses.csv

Simple and beginner-friendly interface

🛠️ Technologies Used
Component	Technology
Programming Language	Python
Storage Format	CSV file
Modules Used	csv, os, datetime
📂 Project Structure
Expense_Tracker/
│
├── Expense_tracker.py     # Main program file
└── expenses.csv           # Auto-generated database file

🚀 How to Run the Project

Make sure Python is installed on your system.

python Expense_tracker.py


Once the program runs, you will see a menu like:

=== Personal Expense Tracker ===
1. Add Expense
2. View Expenses
3. Exit
Enter choice:

🔍 How It Works
1️⃣ Add Expense

User enters:

Category

Amount

Description

Current date is automatically added

Expense is saved into expenses.csv

2️⃣ View Expenses

Displays all recorded expenses

Shows total spending at the bottom

Example Output:

Date: 2025-11-29 | Category: Food | Amount: ₹150 | Desc: Breakfast
Date: 2025-11-29 | Category: Travel | Amount: ₹50 | Desc: Bus Fare

Total Expenses: ₹200

3️⃣ Exit

Stops the program safely

🧠 Learning Outcomes (For Viva)

File handling in Python

Writing & reading CSV data

Menu-driven console applications

Handling validation and user interaction

Using date and time modules

🌟 Future Enhancements

To score more marks, you can add:

Edit / delete expense entries

Category-wise / monthly summary

Graphical analysis using matplotlib

Login system for multiple users

GUI using Tkinter or web UI with Flask

👨‍💻 Author

Yug Patel
Mini Project (Python)
Year: 2025
