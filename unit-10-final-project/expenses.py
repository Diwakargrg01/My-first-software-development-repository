# Functions for working with expenses (no GUI code in this file)
import csv
import os
from datetime import datetime

CATEGORIES = ["Food", "Travel", "Bills", "Shopping", "Other"]
FIELDS = ["date", "description", "category", "amount"]
DATE_FORMAT = "%d/%m/%Y"
MAX_AMOUNT = 1000000


def create_expense(date, description, category, amount):
    # Checks the values and returns an expense, or raises ValueError
    try:
        date = datetime.strptime(date.strip(), DATE_FORMAT).strftime(DATE_FORMAT)
    except ValueError:
        raise ValueError("Date must be like 31/01/2026.")

    description = description.strip()
    if description == "":
        raise ValueError("Please enter a description.")

    if category not in CATEGORIES:
        raise ValueError("Please choose a category.")

    try:
        amount = round(float(amount), 2)
    except ValueError:
        raise ValueError("Amount must be a number, for example 4.50.")

    if not 0 < amount <= MAX_AMOUNT:
        raise ValueError(f"Amount must be more than 0 and up to {MAX_AMOUNT}.")

    return {"date": date, "description": description, "category": category, "amount": amount}


def get_total(expenses):
    total = 0
    for expense in expenses:
        total += expense["amount"]
    return round(total, 2)


def get_category_totals(expenses):
    # Returns a dictionary such as {"Food": 12.5, "Travel": 3.0}
    totals = {}
    for expense in expenses:
        category = expense["category"]
        totals[category] = round(totals.get(category, 0) + expense["amount"], 2)
    return totals


def load_expenses(file_name):
    expenses = []
    if os.path.exists(file_name):
        with open(file_name, "r", newline="", encoding="utf-8") as file:
            for row in csv.DictReader(file):
                expense = create_expense(row["date"], row["description"], row["category"], row["amount"])
                expenses.append(expense)
    return expenses


def save_expenses(file_name, expenses):
    with open(file_name, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(expenses)
