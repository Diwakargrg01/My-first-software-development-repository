# Simple inventory management system
import csv
import os

file_name = "inventory.csv"
inventory = {}

# Load saved products if the file exists
if os.path.exists(file_name):
    with open(file_name, "r", newline="") as file:
        reader = csv.reader(file)
        next(reader)  # skip the heading row
        for row in reader:
            inventory[row[0]] = [int(row[1]), float(row[2])]

running = True

while running:
    print("\nInventory Menu")
    print("1. Add product")
    print("2. Update product")
    print("3. Display inventory")
    print("4. Save and exit")

    choice = input("Choose an option (1-4): ")

    if choice == "1" or choice == "2":
        name = input("Product name: ").strip().lower()

        if name == "":
            print("Product name cannot be empty.")
        elif choice == "1" and name in inventory:
            print("This product already exists.")
        elif choice == "2" and name not in inventory:
            print("Product not found.")
        else:
            try:
                quantity = int(input("Quantity: "))
                price = float(input("Price: "))
                if quantity < 0 or price < 0:
                    print("Quantity and price cannot be negative.")
                else:
                    inventory[name] = [quantity, price]
                    print("Inventory updated.")
            except ValueError:
                print("Please enter numbers only.")

    elif choice == "3":
        if len(inventory) == 0:
            print("The inventory is empty.")
        for name in inventory:
            quantity = inventory[name][0]
            price = inventory[name][1]
            print(f"{name} - Quantity: {quantity}, Price: £{price:.2f}")

    elif choice == "4":
        with open(file_name, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["name", "quantity", "price"])
            for name in inventory:
                writer.writerow([name, inventory[name][0], inventory[name][1]])
        print("Inventory saved. Goodbye!")
        running = False

    else:
        print("Please choose a number from 1 to 4.")
