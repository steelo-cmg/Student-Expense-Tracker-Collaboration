'''
Collaboration Student Budget Tracker project in prepration for WeThinkCode.
'''
import json
import summary



def load_expenses():
    '''
    This function only reads and returns the data inside the
    expenses.json file.
    '''
    try:
        with open("expenses.json", "r") as f:
            return json.load(f)
    except (FileNotFoundError):
        return []


def save_expenses(expenses):
    '''
    This function writes inside the expenses.json file.
    It is called when needed to add/append information in the file.
    '''
    with open("expenses.json", "w") as f:
        json.dump(expenses, f, indent=4)
        return


def add_expenses(expenses):
    '''
    This functions allows the user to add a new expense.
    '''
    user_input = float(input("Please enter the amount/cost of this"
                             " expense: R "))
    chosen_category = input("Please enter the category of this expense.."
                            "\nFood, Transport, Data, "
                            "Online Subscription etc?")
    item_input = input("Please enter the name of the item: ")
    new_expense = {
        "amount": user_input,
        "category": chosen_category,
        "item": item_input
    }
    expenses.append(new_expense)
    save_expenses(expenses)
    print("Thank you.")