Expense Tracker

A simple Expense Tracker built with Python that helps users record, manage, and track daily expenses through a command-line interface. Expense data is stored in a JSON file, allowing records to be saved and reloaded between sessions.

Features

- Add new expenses
- View all expenses in a formatted table
- Search expenses by ID
- Update existing expenses
- Delete expenses
- Calculate total expenses
- Save data to a JSON file
- Reload saved data

Technologies Used

- Python 3
- JSON (for data storage)

Project Structure

Expense-Tracker/
│── expense_tracker.py
│── expenses.json
│── README.md
│── LICENSE
│── .gitignore

How to Run

1. Clone this repository:

git clone https://github.com/your-username/Expense-Tracker.git

2. Navigate to the project folder:

cd Expense-Tracker

3. Run the application:

python expense_tracker.py

Menu

1. Add Expense
2. View All Expenses
3. Search Expense
4. Update Expense
5. Delete Expense
6. Show Total Expense
7. Save Data
8. Reload Data
9. Exit

Example Expense Record

{
    "id": 1,
    "date": "2026-07-10",
    "category": "Food",
    "description": "Lunch",
    "amount": 250.00
}

Learning Objectives

This project demonstrates:

- Python functions
- Lists and dictionaries
- CRUD (Create, Read, Update, Delete) operations
- File handling
- JSON data storage
- Loops and conditional statements
- Exception handling
- Basic financial data management

Future Improvements

- Monthly and yearly expense reports
- Filter expenses by category or date
- Budget planning and tracking
- Expense charts using Matplotlib
- Export reports to CSV or Excel
- SQLite/MySQL database support
- Graphical User Interface (GUI)
- User authentication

Author

Sami Diro

Computer Science Student | AI Engineering Learner

License

This project is licensed under the MIT License.
