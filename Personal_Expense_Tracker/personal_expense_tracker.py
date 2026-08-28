import json
import csv

print("====================================")
print("Welcome to Personal Expense Tracker.")
print("====================================\n")

try:
    with open("Personal_Expense_Tracker.json", "r") as file:
        tracker_data = json.load(file)

except (FileNotFoundError, json.JSONDecodeError):
    tracker_data = {
        "salary": 0,
        "expenses": []
    }

salary = tracker_data["salary"]

def save_data():
    with open("Personal_Expense_Tracker.json", "w") as expense:
        json.dump(tracker_data, expense, indent = 4)

def add_update_salary(salary):
    choice_salary = input("Write add or update to create/modify salary: ").lower()
    print()

    if choice_salary == "add":
        try:
            user_salary = int(input("Enter your salary: "))
            print()
            
        except ValueError:
            print("Invalid input was entered. Enter an integer.\n")

        else:
            salary = user_salary
            tracker_data["salary"] = salary
            
            save_data()

    elif choice_salary == "update":
        try:
            user_salary_up = int(input("Enter your updated salary: "))
            print()
            
        except ValueError:
            print("Invalid input was entered. Enter an integer\n.")

        else:
            salary = user_salary_up
            tracker_data["salary"] = salary

            save_data()
    else:
        print("Error occurred! Enter a valid input such as add or update.\n")    

    return salary

def create_add_expenses(salary):
    while True:
        choice_expenses = input("Write add to select from available expenses option or write create to create one: ").lower()
        print()

        if choice_expenses == "add":
            print("~~~ Select from Expense categories ~~~")
            print("1. Travel.")
            print("2. Food.")
            print("3. Rent.")
            print("4. Shopping.")
            print("5. Health.")
            print("6. Fitness.")
            print("7. Bills.")
            print("8. Back to previous Menu.\n")

            try:
                expenses_categories_choice = int(input("Select an option: "))
                print()
            
            except ValueError:
                print("Only numbers are accepted as input. Please enter a number.\n")

            else:
                match expenses_categories_choice:
                    case 1:
                        try:
                            travel = int(input("Enter amount spent while travelling: "))
                            print()
                        except ValueError:
                            print("Only numbers are accepted as input. Please enter a number.\n")

                        else:
                            expense_record = {
                                "category": "Travel",
                                "amount spent": travel
                            }

                            tracker_data["expenses"].append(expense_record)
                            save_data()
                            print("Expense added successfully!\n")
                        return salary

                    case 2:
                        try:
                            food = int(input("Enter amount spent on food: "))
                            print()
                        except ValueError:
                            print("Only numbers are accepted as input. Please enter a number.\n")

                        else:
                            expense_record = {
                                "category": "Food",
                                "amount spent": food
                            }
                            
                            tracker_data["expenses"].append(expense_record)
                            save_data()
                            print("Expense added successfully!\n")
                        return salary

                    case 3:
                        try:
                            rent = int(input("Enter amount spent on rent: "))
                            print()
                        except ValueError:
                            print("Only numbers are accepted as input. Please enter a number.\n")

                        else:
                            expense_record = {
                                "category": "Rent",
                                "amount spent": rent
                            }
                            
                            tracker_data["expenses"].append(expense_record)
                            save_data()
                            print("Expense added successfully!\n")
                        return salary

                    case 4:
                        try:
                            shopping = int(input("Enter amount spent on shopping: "))
                            print()
                        except ValueError:
                            print("Only numbers are accepted as input. Please enter a number.\n")

                        else:
                            expense_record = {
                                "category": "Shopping",
                                "amount spent": shopping
                            }
                            
                            tracker_data["expenses"].append(expense_record)
                            save_data()
                            print("Expense added successfully!\n")
                        return salary

                    case 5:
                        try:
                            health = int(input("Enter amount spent on health: "))
                            print()
                        except ValueError:
                            print("Only numbers are accepted as input. Please enter a number.\n")

                        else:
                            expense_record = {
                                "category": "Health",
                                "amount spent": health
                            }

                            tracker_data["expenses"].append(expense_record)
                            save_data()
                            print("Expense added successfully!\n")
                        return salary

                    case 6:
                        try:
                            fitness = int(input("Enter amount spent on fitness: "))
                            print()
                        except ValueError:
                            print("Only numbers are accepted as input. Please enter a number.\n")

                        else:
                            expense_record = {
                                "category": "Fitness",
                                "amount spent": fitness
                            }
                            
                            tracker_data["expenses"].append(expense_record)
                            save_data()
                            print("Expense added successfully!\n")
                        return salary

                    case 7:
                        try:
                            bills = int(input("Enter amount spent on bills: "))
                            print()
                        except ValueError:
                            print("Only numbers are accepted as input. Please enter a number.\n")

                        else:
                            expense_record = {
                                "category": "Bills",
                                "amount spent": bills
                            }
                            
                            tracker_data["expenses"].append(expense_record)
                            save_data()
                            print("Expense added successfully!\n")
                        return salary

                    case 8:
                        break

                    case _:
                        print("Invalid option selected. Please select appropriate option.\n")
        elif choice_expenses == "create":
            create_exp = input("Create your custom expense: ")
            print()

            try:
                create_exp_val = int(input(f"Enter value spent for {create_exp}: "))
                print()

            except ValueError:
                print("Only numbers are accepted as input. Please enter a number.\n")

            else:
                expense_record = {
                    "category": f"{create_exp}",
                    "amount spent": create_exp_val
                }
                
                tracker_data["expenses"].append(expense_record)
                save_data()
                print("Expense added successfully!\n")
        return salary

def check_balance():
    total_expenses = 0

    for expense in tracker_data["expenses"]:
        total_expenses += expense["amount spent"]
    remaining_balance = tracker_data["salary"] - total_expenses

    print(f"Remaining balance after expenses: {remaining_balance}\n")

def search_data():
    search_query = input("Write a word to search: ").lower()
    print()

    found = False

    for search in tracker_data["expenses"]:
        if search["category"].lower() == search_query:
            found = True
            print(search, "\n")

    if found == False:
        print("No search results found.\n")

def delete_data():
    delete_query = input("Enter a word to delete: ").lower()
    print()

    matching_indexes = []

    for index, expense in enumerate(tracker_data["expenses"]):
        if expense["category"].lower() == delete_query:
            matching_indexes.append(index)
            print(index, expense)

    if len(matching_indexes) == 0:
        print("No values were found to delete.\n")

    else:
        try:
            delete_index = int(input("Enter index to delete: "))
            print()

        except ValueError:
            print("Enter only integer value.\n")

        else:
            if delete_index in matching_indexes:
                tracker_data["expenses"].pop(delete_index)
                save_data() 
                print("Deleted successfully!\n")

            else:
                print("Invalid index selected.\n")

def export_csv():
    with open("Personal_Expense_Tracker.csv", "w", newline = "") as file_csv:

        normal_writer = csv.writer(file_csv)

        normal_writer.writerow(["Salary", tracker_data["salary"]])
        normal_writer.writerow([])

        writer = csv.DictWriter(file_csv, fieldnames = ["category", "amount spent"])
        writer.writeheader()
        writer.writerows(tracker_data["expenses"])
    print("CSV file Personal_Expense_Tracker.csv was created.\n")

while True:
    print("---- Menu of Personal Expense Tracker ----")
    print("1. Add/Update Salary.")
    print("2. Create/Add expenses.")
    print("3. Check remaining balance after expenses.")
    print("4. Search.")
    print("5. Delete.")
    print("6. Export details as CSV file.")
    print("7. Exit.\n")

    try:
        choice = int(input("Select an option: "))
        print()

    except ValueError:
        print("Only numbers are accepted as input. Please enter a number.\n")

    else:
        match choice:
            case 1:
                salary = add_update_salary(salary)

            case 2:
                salary = create_add_expenses(salary)
            
            case 3:
                check_balance()

            case 4:
                search_data()

            case 5:
                delete_data()

            case 6:
                export_csv()

            case 7:
                break

            case _:
                print("Invalid option selected. Please select appropriate option.\n")

print("******************************************")
print("Thanks for using Personal Expense Tracker.\nHave a nice day!")
print("******************************************")