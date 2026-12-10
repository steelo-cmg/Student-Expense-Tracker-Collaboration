from expenses import load_expenses, add_expenses
from summary import view_all_expenses, category_breakdown, check_budget


def main():
    expenses = load_expenses()
    budget_limit = 500.0 # Example weekly student budget in Rands

    while True:
        print("=== Student Budget & Expense Tracker ===")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Category Breakdown")
        print("4. Check Budget Status")
        print("5. Exit")
        
        try:
            choice = int(input("Choose an option (1-5): "))
            if choice == 1:
                add_expenses(expenses)
            elif choice == 2:
                view_all_expenses(expenses)
            elif choice == 3:
                category_breakdown(expenses)
            elif choice == 4:
                check_budget(expenses, budget_limit)
            elif choice == 5:
                print("Goodbye! Keep tracking your budget.")
                break
            else:
                print("Invalid option. Please enter 1-5.")
        except ValueError:
            print("Please enter a valid option.")


main()