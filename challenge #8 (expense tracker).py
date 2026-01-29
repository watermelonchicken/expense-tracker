import json


try:
    with open('report.json', 'r') as file:
        expenses = json.load(file)
except FileNotFoundError:
    expenses = {"Food": [],
                "Transportation":[],
                "Entertainment":[]
                }
total_expenses = {}

#add spending into expenses logic
#convert string into a integer
#make a menu table

#add expense (where the main function will be)
def add_expense():
        spending = input("add spending: ")
        spend_type, amount = spending.split()
        amount = round(int(amount),2)
        expenses[spend_type].append(amount)
        for key, value in expenses.items():
            total_expenses[key] = sum(value)

#view all expense - just view the expenses inside a file
def view_expenses():
    if expenses.values():
        for key, value in expenses.items():
            for i in value:
                print(f"{key} : {i}")
    else:
        print("No expenses added")



# view  category total - just view expense inside the dictionary
def category_total():
    if expenses.values():
        for key, value in expenses.items():
            print(key, ":", sum(value))
    else:
        print("No expenses to total")

# view category average - divide total  by len of number of spending
def category_average():
    if expenses.values():
        for key, value in expenses.items():
            try:
                print(key , ":", round(sum(value) / len(value),2 ))
            except ZeroDivisionError:
                print(key, ": 0")
    else:
        print("No expenses to average")

# use a max function to return the category and total spending
def highest_spending_category():
    if expenses.values():
        try:
            key_pair_value = max(total_expenses.items(), key=lambda item: item[1])
            highest_key = key_pair_value[0]
            highest_value = key_pair_value[1]
            print(f"highest spending:{highest_key}, Value: {highest_value}")
        except ValueError:
            print("No expenses to highest spending")
    else:
        print("No expenses to highest spending")


print("1. Add expense\n2. View all expenses\n3. View category totals\n4. View category averages\n5. Highest spending category\n6. Save & Exit")

while True:
    choice = input("Enter your choice: ")
    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        category_total()
    elif choice == "4":
        category_average()
    elif choice == "5":
        highest_spending_category()
    elif choice == "6":
        with open('report.json', 'w') as file:
            json.dump(expenses, file)
        print("Thank you for saving")
        break

#what i did well:
# menu structure is correct
#used JSOn correctly
#categories stored properly
#totals, avergaes and highest spending logic mostly work

# issues to fix
#1. using if expenses.values() (line 29) , is not a valid empty check
# use if not any(expenses.values()):, instead
#2. amount = round(int(amount), 2) is wrong as the decimals get lost , use round(float(amount),2) instead
#3. totals expenses only updates when you add something should be outside the function



