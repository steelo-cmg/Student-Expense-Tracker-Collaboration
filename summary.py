import json
import os



# def test_write():
#     test_data = [
#     {"amount": 45.00, "category": "Food","item": "Kota and drink"},
#     {"amount": 25.00, "category": "Data", "item": "Weekly mobile bundle"},
#     {"amount": 105.00, "category": "Utilities", "item": "Weekly electricity"},
#     {"amount": 85.00, "category": "Food", "item": "Burger King"},
# ]

#     with open("expenses.json", "w") as file:
#         json.dump(test_data, file, indent=2)



# test_write()




def view_all_expenses(expenses):
    if not os.path.exists("expenses.json") or os.path.getsize("expenses.json") == 0:
         print("Sorry, the file doesn't exist or it's empty")
         return
    with open("expenses.json", "r", encoding="utf-8") as file:
        data = json.load(file)

        
        
    
    for number, item in enumerate(data, start=1):
        print(f'{number}. [{item["category"]}] R{item["amount"]:.2f} - {item["item"]}')





def category_breakdown(expenses):

   
    
    with open("expenses.json", "r", encoding="utf-8") as file:
            data = json.load(file)
            
    summary = {}
    for item in data:
         category = item["category"]
         summary[category] = summary.get(category, 0) + item["amount"]
        
    
    for key, value  in summary.items():
         print(f"You spent R{value:.2f} on {key}.")
    
def  check_budget(expenses, limit):
      total = 0
      
      with open("expenses.json", "r", encoding="utf-8") as file:
             data = json.load(file)
             for item in data:
                total += item["amount"]
             if total > limit:
                  overspent = total - limit
                  print(f"You went R{overspent:.2f} over your budget.")
             else:
                  print(f"You have R{limit - total:.2f} left in your budget.")

            

            
    

# view_all_expenses("expenses.json")
# category_breakdown("expenses.json")

# check_budget("expenses.json", 300)