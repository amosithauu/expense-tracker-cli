# Expense Tracker CLI

A command-line tool for tracking personal expenses, built in pure **Python** using only the standard library. No external dependencies required.

## Features

- Add expenses with amount, category, description, and date
- List expenses with optional filters by category or month
- Delete expenses by ID
- Category-based spending summary with percentage breakdown
- Simple JSON file storage — no database needed

## Requirements

- Python 3.7+

No pip installs needed — everything uses the standard library.

## Usage

### Add an expense

```bash
python expense_tracker.py add 45.50 food -d "Groceries"
python expense_tracker.py add 12 transport --date 2026-06-15
```

### List expenses

```bash
python expense_tracker.py list
python expense_tracker.py list --category food
python expense_tracker.py list --month 2026-06
```

### Delete an expense

```bash
python expense_tracker.py delete 3
```

### View spending summary

```bash
python expense_tracker.py summary
python expense_tracker.py summary --month 2026-06
```

Example output:

```
Category breakdown:
  housing        250.00  ( 76.5%) ###################
  food            45.50  ( 13.9%) ###
  entertainment   18.75  (  5.7%) #
  transport       12.00  (  3.7%)

Grand total: 326.25
```

## Categories

Suggested categories: `food`, `transport`, `housing`, `utilities`, `entertainment`, `health`, `shopping`, `other`. You can use any label — the tool will just give a friendly warning if it's outside the suggested list.

## Running Tests

```bash
python -m unittest discover tests
```

## Project Structure

```
expense-tracker-cli/
├── expense_tracker.py     # Main CLI application
├── expenses.json           # Sample data
├── tests/
│   └── test_expense_tracker.py
└── README.md
```

## License

MIT
