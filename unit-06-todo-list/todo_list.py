# To-do list manager


def show_menu():
    print("\nTo-Do List")
    print("1. Add task")
    print("2. Complete task")
    print("3. Display tasks")
    print("4. Exit")


def add_task(tasks, name):
    # Each task has a name and starts as not completed
    tasks.append({"name": name, "done": False})


def complete_task(tasks, number):
    # Returns True if the task number exists
    if number < 1 or number > len(tasks):
        return False
    tasks[number - 1]["done"] = True
    return True


def display_tasks(tasks):
    if len(tasks) == 0:
        print("There are no tasks.")
    for number, task in enumerate(tasks, start=1):
        if task["done"]:
            status = "[x]"
        else:
            status = "[ ]"
        print(f"{number}. {status} {task['name']}")


def main():
    tasks = []

    while True:
        show_menu()
        choice = input("Choose an option (1-4): ")

        if choice == "1":
            name = input("Task name: ").strip()
            if name == "":
                print("Task name cannot be empty.")
            else:
                add_task(tasks, name)
                print("Task added.")

        elif choice == "2":
            display_tasks(tasks)
            if len(tasks) > 0:
                try:
                    number = int(input("Task number: "))
                    if complete_task(tasks, number):
                        print("Task completed.")
                    else:
                        print("Task not found.")
                except ValueError:
                    print("Please enter a number.")

        elif choice == "3":
            display_tasks(tasks)

        elif choice == "4":
            print("Goodbye!")
            break

        else:
            print("Please choose a number from 1 to 4.")


main()
