# Personal Expense Tracker

The main goal of this project was to establish a reliable tracker for daily use. The program helps manage salary and expenses, delete stored data when needed, and optionally export the data as a CSV file.

## Language Used

- Python

## Modules Used

- CSV
- JSON

## Functions Created

- `save_data()`
- `add_update_salary()`
- `create_add_expenses()`
- `check_balance()`
- `search_data()`
- `delete_data()`
- `export_csv()`

## Program Flow

- Menus are provided for user to choose from for convenience and easier usability.
- Tracker data is stored in JSON format and can optionally be exported to a CSV file.
- In case of errors user gets a valid error-case output.

## Project Structure

```text
Personal_Expense_Tracker/
├── personal_expense_tracker.py
├── Personal_Expense_Tracker.json
└── Personal_Expense_Tracker.csv
```