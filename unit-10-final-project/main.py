# Personal expense manager - graphical interface
import os
import tkinter as tk
from datetime import datetime
from tkinter import messagebox, ttk

import expenses as ex

# Keep the CSV file in the same folder as this program
FILE_NAME = os.path.join(os.path.dirname(os.path.abspath(__file__)), "expenses.csv")

expenses = []
editing = None  # position of the expense being edited, or None


def show_message(text, colour="green"):
    message_label.config(text=text, foreground=colour)


def save_changes(message):
    try:
        ex.save_expenses(FILE_NAME, expenses)
        show_message(message)
    except OSError:
        show_message("Could not save. Close expenses.csv if it is open.", "red")
    refresh_table()


def refresh_table():
    # Show only the expenses that match the chosen category
    table.delete(*table.get_children())
    chosen = filter_box.get()
    shown = []
    for number, expense in enumerate(expenses):
        if chosen == "All" or expense["category"] == chosen:
            shown.append(expense)
            values = (expense["date"], expense["description"], expense["category"], f"£{expense['amount']:.2f}")
            table.insert("", "end", iid=number, values=values)
    total_label.config(text=f"Total: £{ex.get_total(shown):.2f}")


def clear_form():
    # Empty the form and go back to adding a new expense
    global editing
    editing = None
    date_entry.delete(0, "end")
    date_entry.insert(0, datetime.now().strftime(ex.DATE_FORMAT))
    description_entry.delete(0, "end")
    category_box.set(ex.CATEGORIES[0])
    amount_entry.delete(0, "end")
    save_button.config(text="Add expense")
    show_message("")
    description_entry.focus()


def save_expense():
    try:
        expense = ex.create_expense(date_entry.get(), description_entry.get(), category_box.get(), amount_entry.get())
    except ValueError as error:
        show_message(str(error), "red")
        return

    if editing is None:
        expenses.append(expense)
        message = "Expense added."
    else:
        expenses[editing] = expense
        message = "Expense updated."

    # Make sure the saved expense is visible in the table
    if filter_box.get() != expense["category"]:
        filter_box.set("All")

    clear_form()
    save_changes(message)


def get_selected():
    selected = table.selection()
    if len(selected) == 0:
        show_message("Please select an expense first.", "red")
        return None
    return int(selected[0])


def edit_expense():
    global editing
    number = get_selected()
    if number is None:
        return

    # Copy the selected expense into the form
    clear_form()
    editing = number
    expense = expenses[number]
    date_entry.delete(0, "end")
    date_entry.insert(0, expense["date"])
    description_entry.insert(0, expense["description"])
    category_box.set(expense["category"])
    amount_entry.insert(0, f"{expense['amount']:.2f}")
    save_button.config(text="Save changes")


def delete_expense():
    number = get_selected()
    if number is None:
        return
    if messagebox.askyesno("Delete expense", f"Delete '{expenses[number]['description']}'?"):
        expenses.pop(number)
        clear_form()
        save_changes("Expense deleted.")


def show_summary():
    totals = ex.get_category_totals(expenses)
    if len(totals) == 0:
        text = "There are no expenses yet."
    else:
        lines = []
        for category in totals:
            lines.append(f"{category}: £{totals[category]:.2f}")
        lines.append(f"\nTotal: £{ex.get_total(expenses):.2f}")
        text = "\n".join(lines)
    messagebox.showinfo("Summary", text)


# Main window
window = tk.Tk()
window.title("Personal Expense Manager")
window.geometry("620x540")
window.minsize(560, 460)

# Form for adding and editing expenses
form = ttk.Frame(window, padding=15)
form.pack(fill="x")
form.columnconfigure(1, weight=1)

ttk.Label(form, text="Date").grid(row=0, column=0, sticky="w", pady=4)
date_entry = ttk.Entry(form)
date_entry.grid(row=0, column=1, sticky="ew", padx=(10, 0))

ttk.Label(form, text="Description").grid(row=1, column=0, sticky="w", pady=4)
description_entry = ttk.Entry(form)
description_entry.grid(row=1, column=1, sticky="ew", padx=(10, 0))

ttk.Label(form, text="Category").grid(row=2, column=0, sticky="w", pady=4)
category_box = ttk.Combobox(form, values=ex.CATEGORIES, state="readonly")
category_box.grid(row=2, column=1, sticky="ew", padx=(10, 0))

ttk.Label(form, text="Amount (£)").grid(row=3, column=0, sticky="w", pady=4)
amount_entry = ttk.Entry(form)
amount_entry.grid(row=3, column=1, sticky="ew", padx=(10, 0))

form_buttons = ttk.Frame(form)
form_buttons.grid(row=4, column=1, sticky="e", pady=(8, 0))
clear_button = ttk.Button(form_buttons, text="Clear", command=clear_form)
clear_button.pack(side="left", padx=(0, 8))
save_button = ttk.Button(form_buttons, text="Add expense", command=save_expense)
save_button.pack(side="left")

message_label = ttk.Label(form, text="")
message_label.grid(row=5, column=0, columnspan=2, sticky="w")

# Category filter
filter_frame = ttk.Frame(window, padding=(15, 0, 15, 8))
filter_frame.pack(fill="x")
ttk.Label(filter_frame, text="Show").pack(side="left")
filter_box = ttk.Combobox(filter_frame, values=["All"] + ex.CATEGORIES, state="readonly", width=12)
filter_box.set("All")
filter_box.pack(side="left", padx=(10, 0))
filter_box.bind("<<ComboboxSelected>>", lambda event: refresh_table())

# Total and buttons
bottom = ttk.Frame(window, padding=15)
bottom.pack(side="bottom", fill="x")
total_label = ttk.Label(bottom, text="Total: £0.00", font=("Arial", 12, "bold"))
total_label.pack(side="left")
delete_button = ttk.Button(bottom, text="Delete", command=delete_expense)
delete_button.pack(side="right")
edit_button = ttk.Button(bottom, text="Edit", command=edit_expense)
edit_button.pack(side="right", padx=8)
summary_button = ttk.Button(bottom, text="Summary", command=show_summary)
summary_button.pack(side="right")

# Table of expenses
table_frame = ttk.Frame(window, padding=(15, 0))
table_frame.pack(fill="both", expand=True)
columns = ("date", "description", "category", "amount")
table = ttk.Treeview(table_frame, columns=columns, show="headings", selectmode="browse")
table.heading("date", text="Date", anchor="w")
table.heading("description", text="Description", anchor="w")
table.heading("category", text="Category", anchor="w")
table.heading("amount", text="Amount", anchor="e")
table.column("date", width=90)
table.column("description", width=230)
table.column("category", width=110)
table.column("amount", width=100, anchor="e")
scrollbar = ttk.Scrollbar(table_frame, command=table.yview)
table.config(yscrollcommand=scrollbar.set)
scrollbar.pack(side="right", fill="y")
table.pack(side="left", fill="both", expand=True)

# Pressing Enter also saves the expense
window.bind("<Return>", lambda event: save_expense())

try:
    expenses = ex.load_expenses(FILE_NAME)
except (KeyError, AttributeError, TypeError, ValueError):
    # Stop here so the damaged file is not overwritten
    messagebox.showerror("Error", "expenses.csv could not be read. Please check the file.")
    window.destroy()
else:
    clear_form()
    refresh_table()
    window.mainloop()
