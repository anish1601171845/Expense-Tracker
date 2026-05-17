# Expense Tracker Program

expenses = []

while True:

    print("\n====== Expense Tracker ======")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Show Total Expense")
    print("4. Exit")

    choice = input("Enter your choice: ")

    # Add Expense
    if choice == "1":

        item = input("Enter expense name: ")
        amount = float(input("Enter amount: "))

        expenses.append([item, amount])

        print("✅ Expense Added Successfully!")

    # View Expenses
    elif choice == "2":

        if len(expenses) == 0:
            print("No expenses found!")

        else:
            print("\n----- Expense List -----")

            for item, amount in expenses:
                print(item, "=", amount)

    # Total Expense
    elif choice == "3":

        total = 0

        for item, amount in expenses:
            total += amount

        print("\n💰 Total Expense =", total)

    # Exit Program
    elif choice == "4":

        print("Thank You for Using Expense Tracker!")
        break

    # Invalid Choice
    else:
        print("❌ Invalid Choice! Please try again.")
