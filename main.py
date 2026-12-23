from datetime import date, datetime
import csv 
import matplotlib.pyplot as plt
def show_expense_charts():
    category_totals = {}
    monthly_totals = {}

    try:
        with open("expenses.csv", "r") as file:
            reader = csv.reader(file)

            for row in reader:
                if len(row) != 4:
                    continue

                try:
                    date = row[0]
                    amount = float(row[1])
                    category = row[2]
                except ValueError:
                    continue

                category_totals[category] = category_totals.get(category, 0) + amount

                month = date[:7]
                monthly_totals[month] = monthly_totals.get(month, 0) + amount

    except FileNotFoundError:
        print("No expenses found!")
        return

    if not category_totals:
        print("No expenses available for charts!")
        return

    plt.figure(figsize=(7, 5))
    plt.pie(category_totals.values(), labels=category_totals.keys(), autopct="%1.1f%%")
    plt.title("Category-wise Expenses")
    plt.show()

    plt.figure(figsize=(7, 5))
    months = sorted(monthly_totals.keys())
    amounts = [monthly_totals[m] for m in months]

    plt.bar(months, amounts)
    plt.title("Monthly Expenses")
    plt.xlabel("Month")
    plt.ylabel("Amount")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()
print("================================")
print("   SMART STUDENT EXPENSE TRACKER")
print("================================")

print("\nWelcome to Expense Tracker!")

print("\n1. Add Expense")
print("2. View Expenses")
print("3. Monthly Summary")
print("4. Exit")
print("5. View Expense chart")
choice = input("\nEnter your choice: ")    
def new_func(row):
    expense_date = row[0]
    return expense_date

if choice == "1":
    amount = float(input("Enter expense amount: "))
    category = input("Enter expense category: ")
    description = input("Enter description: ")
    expense_date = datetime.today().strftime("%Y-%m-%d")
    with open("expenses.csv", "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([expense_date, amount, category, description])

    print("\nExpense added successfully!")
    print("Amount:", amount)
    print("Category:", category)
    print("Description:", description)




elif choice == "2":
    print("\n----- YOUR EXPENSES -----")

    with open("expenses.csv", "r") as file:
        reader = csv.reader(file)

        for row in reader:
            if len(row) == 3:
                print("Date: Not recorded (old entry)")
                print("Amount:", row[0])
                print("Category:", row[1])
                print("Description:", row[2])

            elif len(row) == 4:
                print("Date:", row[0])
                print("Amount:", row[1])
                print("Category:", row[2])
                print("Description:", row[3])

                print("--------------------")
        print("No expenses recorded yet.")

 
    
elif choice == "3":
    print("\n----- EXPENSE SUMMARY -----")

    monthly_totals = {}
    category_totals = {}
    total = 0
    count = 0
    highest = 0

    try:
        with open("expenses.csv", "r") as file:
            reader = csv.reader(file)

            for row in reader:
                if len(row) != 4:
                    continue

                try:
                    expense_date = row[0]
                    amount = float(row[1])
                    category = row[2]
                except (ValueError, IndexError):
                    continue

                month = expense_date[:7]

                monthly_totals[month] = monthly_totals.get(month, 0) + amount

                category_totals[category] = category_totals.get(category, 0) + amount

                total += amount
                count += 1
                highest = max(highest, amount)

        print("Total Expenses:", total)
        print("Number of Transactions:", count)
        print("Highest Expense:", highest)

        print("\n----- MONTHLY SPENDING -----")
        for month, amount in monthly_totals.items():
            print(month, ":", amount)

        print("\n----- CATEGORY-WISE SPENDING -----")
        for category, amount in category_totals.items():
            print(category, ":", amount)

    except FileNotFoundError:
        print("No expenses recorded yet.")
        
elif choice == "4":
        print("Thank you for using Expense Tracker!") 

elif choice == "5":
        show_expense_charts()

else:
        print("Invalid choice!")
 