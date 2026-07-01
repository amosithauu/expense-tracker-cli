#!/usr/bin/env python3
"""
Expense Tracker CLI
A simple command-line tool for tracking personal expenses, built with
argparse and JSON file storage. No external dependencies required.
"""

import argparse
import json
import os
import sys
from datetime import datetime
from pathlib import Path

DATA_FILE = Path(__file__).parent / "expenses.json"

VALID_CATEGORIES = [
    "food", "transport", "housing", "utilities",
    "entertainment", "health", "shopping", "other"
]


def load_expenses():
    if not DATA_FILE.exists():
        return []
    with open(DATA_FILE, "r") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []


def save_expenses(expenses):
    with open(DATA_FILE, "w") as f:
        json.dump(expenses, f, indent=2)


def next_id(expenses):
    if not expenses:
        return 1
    return max(e["id"] for e in expenses) + 1


def cmd_add(args):
    expenses = load_expenses()

    category = args.category.lower()
    if category not in VALID_CATEGORIES:
        print(f"Warning: '{category}' is not a standard category. "
              f"Suggested categories: {', '.join(VALID_CATEGORIES)}")

    entry = {
        "id": next_id(expenses),
        "amount": round(args.amount, 2),
        "category": category,
        "description": args.description or "",
        "date": args.date or datetime.now().strftime("%Y-%m-%d"),
    }
    expenses.append(entry)
    save_expenses(expenses)
    print(f"Added expense #{entry['id']}: {entry['amount']} ({entry['category']}) on {entry['date']}")


def cmd_list(args):
    expenses = load_expenses()

    if args.category:
        expenses = [e for e in expenses if e["category"] == args.category.lower()]
    if args.month:
        expenses = [e for e in expenses if e["date"].startswith(args.month)]

    if not expenses:
        print("No expenses found.")
        return

    expenses.sort(key=lambda e: e["date"])

    print(f"{'ID':<5}{'Date':<12}{'Category':<14}{'Amount':<10}Description")
    print("-" * 60)
    for e in expenses:
        print(f"{e['id']:<5}{e['date']:<12}{e['category']:<14}{e['amount']:<10}{e['description']}")

    total = sum(e["amount"] for e in expenses)
    print("-" * 60)
    print(f"Total: {total:.2f}")


def cmd_delete(args):
    expenses = load_expenses()
    filtered = [e for e in expenses if e["id"] != args.id]

    if len(filtered) == len(expenses):
        print(f"No expense found with id {args.id}")
        sys.exit(1)

    save_expenses(filtered)
    print(f"Deleted expense #{args.id}")


def cmd_summary(args):
    expenses = load_expenses()

    if args.month:
        expenses = [e for e in expenses if e["date"].startswith(args.month)]

    if not expenses:
        print("No expenses to summarize.")
        return

    totals = {}
    for e in expenses:
        totals[e["category"]] = totals.get(e["category"], 0) + e["amount"]

    grand_total = sum(totals.values())

    print("Category breakdown:")
    for category, amount in sorted(totals.items(), key=lambda x: -x[1]):
        pct = (amount / grand_total) * 100
        bar = "#" * int(pct // 4)
        print(f"  {category:<14} {amount:>8.2f}  ({pct:5.1f}%) {bar}")

    print(f"\nGrand total: {grand_total:.2f}")


def build_parser():
    parser = argparse.ArgumentParser(
        prog="expense_tracker",
        description="Track and summarize your personal expenses from the command line."
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    add_parser = subparsers.add_parser("add", help="Add a new expense")
    add_parser.add_argument("amount", type=float, help="Expense amount")
    add_parser.add_argument("category", help="Expense category (e.g. food, transport)")
    add_parser.add_argument("-d", "--description", help="Optional description")
    add_parser.add_argument("--date", help="Date in YYYY-MM-DD format (defaults to today)")
    add_parser.set_defaults(func=cmd_add)

    list_parser = subparsers.add_parser("list", help="List expenses")
    list_parser.add_argument("-c", "--category", help="Filter by category")
    list_parser.add_argument("-m", "--month", help="Filter by month, format YYYY-MM")
    list_parser.set_defaults(func=cmd_list)

    delete_parser = subparsers.add_parser("delete", help="Delete an expense by id")
    delete_parser.add_argument("id", type=int, help="Expense id to delete")
    delete_parser.set_defaults(func=cmd_delete)

    summary_parser = subparsers.add_parser("summary", help="Show spending summary by category")
    summary_parser.add_argument("-m", "--month", help="Filter by month, format YYYY-MM")
    summary_parser.set_defaults(func=cmd_summary)

    return parser


def main():
    parser = build_parser()
    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
