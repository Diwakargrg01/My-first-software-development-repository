# Expense tracker with a graphical interface
import csv
import os
import tkinter as tk
from tkinter import messagebox, ttk

# Keep the CSV file in the same folder as this program
FILE_NAME = os.path.join(os.path.dirname(os.path.abspath(__file__)), "expenses.csv")
CATEGORIES = ["Food", "Travel", "Bills", "Shopping", "Other"]
MAX_AMOUNT = 1000000

expenses = []


def load_expenses():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r", newline="", encoding="utf-8") as file:
            reader = csv.reader(file)
            next(reader)  # skip the heading row
            for row in reader:
                expenses.append([row[0], row[1], float(row[2])])


def save_expenses():
    with open(FILE_NAME, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["description", "category", "amount"])
        writer.writerows(expenses)


def show_message(text, colour):
    message_label.config(text=text, foreground=colour)


def refresh_table():
    # Clear the table and fill it again from the list
    table.delete(*table.get_children())
    total = 0
    for number, expense in enumerate(expenses):
        description, category, amount = expense
        table.insert("", "end", iid=number, values=(description, category, f"£{amount:.2f}"))
        total += amount
    total_label.config(text=f"Total: £{total:.2f}")


def add_expense():
    description = description_entry.get().strip()
    category = category_box.get()

    if description == "":
        show_message("Please enter a description.", "red")
        description_entry.focus()
        return

    try:
        amount = round(float(amount_entry.get()), 2)
    except ValueError:
        show_message("Amount must be a number, for example 4.50.", "red")
        amount_entry.focus()
        return

    if not 0 < amount <= MAX_AMOUNT:
        show_message(f"Amount must be more than 0 and up to {MAX_AMOUNT}.", "red")
        amount_entry.focus()
        return

    expenses.append([description, category, amount])
    save_expenses()
    refresh_table()

    # Clear the boxes ready for the next expense
    description_entry.delete(0, "end")
    amount_entry.delete(0, "end")
    description_entry.focus()
    show_message("Expense added.", "green")


def delete_expense():
    selected = table.selection()
    if len(selected) == 0:
        show_message("Please select an expense to delete.", "red")
        return

    number = int(selected[0])
    if messagebox.askyesno("Delete expense", f"Delete '{expenses[number][0]}'?"):
        expenses.pop(number)
        save_expenses()
        refresh_table()
        show_message("Expense deleted.", "green")


# Main window
window = tk.Tk()
window.title("Expense Tracker")
window.geometry("520x460")
window.minsize(460, 400)

# Form for adding an expense
form = ttk.Frame(window, padding=15)
form.pack(fill="x")
form.columnconfigure(1, weight=1)

ttk.Label(form, text="Description").grid(row=0, column=0, sticky="w", pady=4)
description_entry = ttk.Entry(form)
description_entry.grid(row=0, column=1, sticky="ew", padx=(10, 0))

ttk.Label(form, text="Category").grid(row=1, column=0, sticky="w", pady=4)
category_box = ttk.Combobox(form, values=CATEGORIES, state="readonly")
category_box.set(CATEGORIES[0])
category_box.grid(row=1, column=1, sticky="ew", padx=(10, 0))

ttk.Label(form, text="Amount (£)").grid(row=2, column=0, sticky="w", pady=4)
amount_entry = ttk.Entry(form)
amount_entry.grid(row=2, column=1, sticky="ew", padx=(10, 0))

add_button = ttk.Button(form, text="Add expense", command=add_expense)
add_button.grid(row=3, column=1, sticky="e", pady=(8, 0))

message_label = ttk.Label(form, text="")
message_label.grid(row=4, column=0, columnspan=2, sticky="w")

# Total and delete button
bottom = ttk.Frame(window, padding=15)
bottom.pack(side="bottom", fill="x")
total_label = ttk.Label(bottom, text="Total: £0.00", font=("Arial", 12, "bold"))
total_label.pack(side="left")
delete_button = ttk.Button(bottom, text="Delete selected", command=delete_expense)
delete_button.pack(side="right")

# Table of expenses
table_frame = ttk.Frame(window, padding=(15, 0))
table_frame.pack(fill="both", expand=True)
table = ttk.Treeview(table_frame, columns=("description", "category", "amount"), show="headings", selectmode="browse")
table.heading("description", text="Description", anchor="w")
table.heading("category", text="Category", anchor="w")
table.heading("amount", text="Amount", anchor="e")
table.column("description", width=220)
table.column("category", width=110)
table.column("amount", width=100, anchor="e")
scrollbar = ttk.Scrollbar(table_frame, command=table.yview)
table.config(yscrollcommand=scrollbar.set)
scrollbar.pack(side="right", fill="y")
table.pack(side="left", fill="both", expand=True)

# Pressing Enter also adds the expense
window.bind("<Return>", lambda event: add_expense())

load_expenses()
refresh_table()
description_entry.focus()
window.mainloop()
