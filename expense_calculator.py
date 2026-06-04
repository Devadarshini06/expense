expenses = []

try:
    with open("expenses.txt", "r") as file:
        for line in file:
            item, amount, category = line.strip().split(",")
            expenses.append([item, float(amount), category])
except FileNotFoundError:
    pass


def save_expenses():
    with open("expenses.txt", "w") as file:
        for expense in expenses:
            file.write(f"{expense[0]},{expense[1]},{expense[2]}\n")


def add_expense():
    item = input("Enter expense name: ")
    amount = float(input("Enter amount: "))
    category = input("Enter category (Food/Travel/Shopping/etc): ")

    expenses.append([item, amount, category])

    save_expenses()

    print("Expense added successfully!\n")


def view_expenses():
    if not expenses:
        print("No expenses found.\n")
        return

    print("\n===== Expense List =====")

    for i, expense in enumerate(expenses, start=1):
        print(
            f"{i}. {expense[0]} | ₹{expense[1]} | Category: {expense[2]}"
        )

    print()


def delete_expense():
    view_expenses()

    if not expenses:
        return

    try:
        num = int(input("Enter expense number to delete: "))

        if 1 <= num <= len(expenses):
            removed = expenses.pop(num - 1)

            save_expenses()

            print(f"{removed[0]} deleted successfully!\n")

        else:
            print("Invalid expense number.\n")

    except ValueError:
        print("Please enter a valid number.\n")


def search_expense():
    keyword = input("Enter expense name to search: ").lower()

    found = False

    for expense in expenses:
        if keyword in expense[0].lower():
            print(
                f"{expense[0]} | ₹{expense[1]} | {expense[2]}"
            )
            found = True

    if not found:
        print("No matching expense found.\n")


def total_expense():
    total = sum(expense[1] for expense in expenses)

    print(f"\nTotal Expense: ₹{total}\n")


def category_summary():
    summary = {}

    for item, amount, category in expenses:
        summary[category] = summary.get(category, 0) + amount

    print("\n===== Category Summary =====")

    for category, total in summary.items():
        print(f"{category}: ₹{total}")

    print()


def menu():
    while True:

        print("====== Expense Tracker ======")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Delete Expense")
        print("4. Search Expense")
        print("5. Total Expense")
        print("6. Category Summary")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            delete_expense()

        elif choice == "4":
            search_expense()

        elif choice == "5":
            total_expense()

        elif choice == "6":
            category_summary()

        elif choice == "7":
            print("Goodbye!")
            break

        else:
            print("Invalid choice!\n")


menu()