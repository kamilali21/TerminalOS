
import sys

import logging
import random 


logging.basicConfig(
    level=logging.WARNING,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
wins = 0
losses = 0
draws = 0
items = []
stocks = []
tasks = []
status = []
students = []
grades = []
contacts = []
phones = []
foods = []
transports = []
shoppings = []
bills = []

def add_tasks(task):
    tasks.append(task)
    status.append('Pending')
    
def del_tasks(delete):
    
    del tasks[delete]  
    del status[delete]
    
    
def complete_tasks(mark):
    
    status[mark] = 'compeleted'



def add_product(name, stock):
    assert stock >= 0, "Stock cannot be negative"

    if name in items:
        print("Product already exists!")
        return

    items.append(name)
    stocks.append(stock)
    print("Product added successfully!")


def remove_product(index):
    try:
        removed_item = items[index]

        del items[index]
        del stocks[index]

        print(f"{removed_item} removed successfully!")

    except IndexError:
        print("Invalid item number!")


def search_product(product):
    if product in items:
        position = items.index(product)
        print(f"Product: {items[position]}")
        print(f"Stock: {stocks[position]}")
    else:
        print("Product not found!")


def restock_inventory(name, quantity):
    assert quantity >= 0, "Quantity cannot be negative"

    if name in items:
        position = items.index(name)
        stocks[position] += quantity

        print(f"{name} restocked successfully!")
        print(f"Current stock: {stocks[position]}")
    else:
        print("Product not found!")


def sell_product(name):
    if name not in items:
        print("Product not found!")
        return

    position = items.index(name)

    if stocks[position] <= 0:
        logging.warning("Out of stock!")
        return

    stocks[position] -= 1

    print(f"{name} sold successfully!")
    print(f"Remaining stock: {stocks[position]}")

    if stocks[position] <= 2:
        logging.warning(f"Low stock warning for {name}!")


def show_inventory():
    if len(items) == 0:
        logging.warning("Inventory is empty!")
        return

    print("\n----- INVENTORY -----")

    for index, item in enumerate(items):
        print(f"{index}. {item} - Stock: {stocks[index]}")



def add_students(names, numbers):

    if len(names) == 0:
        print('Name cannot be empty')
        return None

    students.append(names)
    grades.append(numbers)

    return students, grades


def delete_students(index):

    if len(students) != 0:
        del students[index]
        del grades[index]
        return students, grades

    return None


def search_students(name):

    if name in students:
        position = students.index(name)
        return name, grades[position]

    return 'Student not found'



def add_contacts(name,number):
    
    contacts.append(name)
    phones.append(number)
    
    
def update_contacts(no,new_nam,new_num):   
    if no in contacts:
        position = contacts.index(no)
        contacts[position] = new_nam
        phones[position] = new_num
    else:
        print('No Contact Found')
    
    
     
def del_contacts(nomre):
    if nomre in contacts:
        position = contacts.index(nomre)
        del contacts[position]
        del phones[position]
    else:
        print('No Contact Found')
        
    

def search_contacts(nome):
    
    if nome in contacts:
        position = contacts.index(nome)
        print(f'Number Found!: {phones[position]}')
    else:
        print('Contact not found!')



def sort_contacts(type):

    if type == 'A':
        contacts.sort()
        phones.sort()

    if type == 'R':
        contacts.reverse()
        phones.reverse()
    else:
        
        print("Invalid option.")
        
    for index, contact in enumerate(contacts):
            print(f'{index}: {contact}: {phones[index]}')
            


def add_expenses(exp):
    
    exp_type = input('Enter type of expense: ')
    if exp_type == 'food':
        foods.append(exp)
        return 'Food Expense Added'
    elif exp_type == 'transport':
        transports.append(exp)
        return 'transport expense added!'
    elif exp_type == 'shopping':
        shoppings.append(exp)
        return 'shopping expense added!'
    elif exp_type == 'bill':
        bills.append(exp)
        return'bill expense added'
    
    return 'typo error!expense not added try again'

def del_expenses(category,val_no):
    
    if category == 'food' and val_no<len(foods):

        del foods[val_no] 
        print(f'food expense #{val_no} deleted!')
    
    elif category == 'transport'and val_no<len(transports):
        del transports[val_no]
        print(f'transport expense #{val_no} deleted!')
    elif category == 'shopping'and val_no<len(shoppings):
        del shoppings[val_no]
        print(f'shopping expense #{val_no} deleted!')
    elif category == 'bill'and val_no<len(bills):
        del bills[val_no]
        print(f'bill expense #{val_no} deleted!')
    else:
        print('invalid category/index')
    

def minmax_expenses(choice):
    

    all_expenses = foods + transports + shoppings + bills

    if len(all_expenses) == 0:
        return 'No expenses added yet.'

    if choice.upper() == 'L':
        return f'Largest expense = {max(all_expenses)}'

    elif choice.upper() == 'S':
        return f'Smallest expense = {min(all_expenses)}'

    return 'Invalid option.'



print("+-------------------------------------------+")
print("|         TERMINAL OPERATING SYSTEM         |")
print("+-------------------------------------------+")
print("| 1.  Task Manager                          |")
print("| 2.  Inventory Manager                     |")
print("| 3.  Student Grade Manager                 |")
print("| 4.  Contact Book                          |")
print("| 5.  Expense Tracker                       |")
print("| 6.  Notes                                 |")
print("| 7.  Calculator                            |")
print("| 8.  Games                                 |")
print("| 9.  Settings                              |")
print("|10.  System Statistics                     |")
print("|11.  Exit                                  |")
print("+-------------------------------------------+")
while True:
    program = int(input('choose any option from terminal OS menu: '))
    if program == 1:
        while True:
            print(' ------------------------ ')
            print('|     TASK MANAGER       |')
            print(' ------------------------ ')
            print('|1 - Add Task            |')
            print('|2 - Delete Task         |')
            print('|3 - Mark Completed      |')
            print('|4 - Show All Tasks      |')
            print('|5 - Show Pending Tasks  |')
            print('|6 - Show Completed Tasks|')
            print('|7 - Show Latest 3 Tasks |')
            print('|8 - Exit                |')
            print(' ------------------------')
            user_input = int(input('Enter your choice: '))
            if user_input == 1:
                while True:
                    text = input(f' task {len(tasks)+1}: ')
                    
                    if text == '':
                        print('Find something to do my nigger!')
                        continue
                    
                    
                    if text == 'done':
                        break
                    add_tasks(text)
            elif user_input == 2:
                
                task_del = int(input('which task to del?: '))
                if task_del < len(tasks):
                    del_tasks(task_del)
                    print('task deleted')
                else:
                    print('indexing starts from 0 try one number behind!')
                    continue
            elif user_input== 3:
                
                task_status = int(input('which task to mark?'))
                if task_status < len(tasks):
                
                    complete_tasks(task_status)
                    print('status updated!')
                else:
                    print('indexing starts from 0 try one number behind!')
                    continue
                    
                
            elif user_input== 4:
                
                for index, task in enumerate(tasks):
                    print(f'{index} :{task} is {status[index ]}')
                
            elif user_input == 5:
                
                for index, stat in enumerate(status):
                    if stat == 'Pending':
                        print(f'{index} : {tasks[index]} is {status[index]}')
            
            elif user_input == 6:
                count = 0

                for index, stat in enumerate(status):
                    if stat == 'compeleted':
                        print(f'{index}: {tasks[index]}')
                        count += 1

                if count == 0:
                    print("None completed yet!")
                    
                
            elif user_input == 7:
                if len(tasks)!=0:
                    latest = tasks[-3:]

                    for i, task in enumerate(latest, start=1):
                        print(f"{i}. {task}")
                        
            elif user_input == 8:
                print('program Task Manager terminated')
                break   
            else:
                print('invalid choice')
                continue 

    if program ==2:
        while True:
            print(" ----------------------- ")
            print("|   INVENTORY MANAGER   |")
            print(" ----------------------- ")
            print("| 1 - Add Product       |")
            print("| 2 - Remove Product    |")
            print("| 3 - Search Product    |")
            print("| 4 - Restock Inventory |")
            print("| 5 - Sell Product      |")
            print("| 6 - Show Inventory    |")
            print("| 7 - Exit              |")
            print(" ----------------------- ")

            try:
                user_choice = int(input("Choose menu option: "))

            except ValueError:
                print("Please enter a valid number!")
                continue

            if user_choice == 1:

                while True:
                    product = input("Enter product name (or done): ").strip()

                    if product.lower() == "done":
                        break

                    try:
                        stock = int(input("Enter stock value: "))
                        add_product(product, stock)

                    except ValueError:
                        print("Stock must be a number!")

                    except AssertionError as error:
                        print(error)

            elif user_choice == 2:

                try:
                    item_no = int(input("Enter item number: "))
                    remove_product(item_no)

                except ValueError:
                    print("Please enter a valid number!")

            elif user_choice == 3:

                item_name = input("Enter product name: ").strip()
                search_product(item_name)

            elif user_choice == 4:

                item_name = input("Which item do you want to restock? ").strip()

                try:
                    quantity = int(input("Enter quantity to add: "))
                    restock_inventory(item_name, quantity)

                except ValueError:
                    print("Quantity must be a number!")

                except AssertionError as error:
                    print(error)

            elif user_choice == 5:

                item_name = input("Which item do you want to sell? ").strip()
                sell_product(item_name)

            elif user_choice == 6:

                show_inventory()

            elif user_choice == 7:

                print("Program Inventory Manager terminated!")
                break

            else:
                print("Invalid option!")
    
    if program == 3:
        
        while True:
            print(" ----------------------------- ")
            print("|       STUDENT GRADEBOOK     |")
            print(" ----------------------------- ")
            print('|1 - Add Student              |')
            print('|2 - Show Students            |')
            print('|3 - Delete Student           |')
            print('|4 - Search Student           |')
            print('|5 - Show Average Marks       |')
            print('|6 - Show Topper              |')
            print('|7 - Show Pass/Fail Students  |')
            print('|8 - Exit                     |')
            print(" -----------------------------")
            try:
                user_choice = int(input('Choose option: '))
            except ValueError:
                print('Invalid option')
                continue

            if user_choice == 1:

                while True:

                    student = input('Enter name (or done): ')

                    if student.lower() == 'done':
                        break

                    try:
                        points = int(input('Enter grade: '))
                    except ValueError:
                        print('Grade must be a number')
                        continue

                    if points < 0 or points > 100:
                        print('Grade must be between 0 and 100')
                        continue

                    add_students(student, points)

            elif user_choice == 2:

                if len(students) == 0:
                    print('No students found')

                else:
                    print('\nStudent List')

                    for index, student in enumerate(students):
                        print(index, student, grades[index])

            elif user_choice == 3:

                if len(students) == 0:
                    print('No students to delete')

                else:
                    try:
                        delete = int(input('Enter index no: '))
                        delete_students(delete)
                        print('Student deleted')

                    except (ValueError, IndexError):
                        print('Invalid index')

            elif user_choice == 4:

                search = input('Enter name: ')
                print(search_students(search))

            elif user_choice == 5:

                if len(grades) == 0:
                    print('No students found')

                else:
                    avg = sum(grades) / len(grades)
                    print('Average Marks:', avg)

            elif user_choice == 6:

                if len(grades) == 0:
                    print('No students found')

                else:
                    highest = max(grades)
                    position = grades.index(highest)

                    print('Topper:', students[position])
                    print('Marks:', highest)

            elif user_choice == 7:

                if len(students) == 0:
                    print('No students found')

                else:
                    passing_grade = 50

                    for i in range(len(students)):

                        student = students[i]
                        grade = grades[i]

                        if grade >= passing_grade:
                            print(f'{student} passed with a score of {grade}')
                        else:
                            print(f'{student} failed with a score of {grade}')

            elif user_choice == 8:

                print('Program Gradebook terminated')
                break

            else:
                print('Invalid option')
    
    if program == 4:
        
        
        while True:
            print(' --------------------- ')
            print('|     PHONEBOOK       |')
            print(' --------------------- ')                
            print('| 1. ADD    CONTACTS  |')    
            print('| 2. UPDATE CONTACTS  |')    
            print('| 3. DELETE CONTACTS  |')    
            print('| 4. SEARCH CONTACTS  |')    
            print('| 5. SORT   CONTACTS  |')
            print('| 6. SHOW   CONTACTS  |')
            print('| 7. EXIT  CONTACTS   |')      
            print(' --------------------- ') 

            user_choice = int(input('Choose option: '))
            if user_choice == 1:
                while True:
                    info = input('Enter Contact Name or type exit: ')
                    if info == 'exit':
                        break
                    ph_no = input('Enter Phone Number with contacts initials: ')
                    add_contacts(info, ph_no)
                    print('Contact added Successfully!')
                
                    continue
            
            elif user_choice == 2:
                
                wch_cnt = input('Enter contact name to update: ')
                upd_name = input('Enter new Name: ')
                upd_no = input('Enter new Number: ')
                update_contacts(wch_cnt,upd_name,upd_no)
                print('Contact Updated Successfully!')
            
            elif user_choice == 3:
                
                delete = input('Enter Name to delete: ')
                del_contacts(delete)
                print('Contact Deleted Successfully!')
                
            elif user_choice == 4:
                
                search = input('Type Contact Name: ')
                search_contacts(search)
                
            elif user_choice == 5:
                
                order = input('Type cap A(asc)orR(reverse) for orders: ')
                sort_contacts(order)
                
            
            elif user_choice == 6:
                if len(contacts)!= 0:
                    for index, contact in enumerate(contacts):
                        print(f'{index}: {contact}: {phones[index]}')
                else:
                    print('No contacts found!')
            
            elif user_choice == 7:
                print('Exited ContactBook successfully!')
                break
    
    if program == 5:
        
        while True:
            print(' -------------------------- ')
            print('|     EXPENSE TRACKER      |')
            print(' -------------------------- ')
            print('|1 - Add Expenses          |')
            print('|2 - Delete Expenses       |')
            print('|3 - ShowTotal Expenditures|')
            print('|4 - Show Highest/Lowest   |')
            print('|5 - Show Average Spending |')
            print('|6 - Exit                  |')
            print(' -------------------------- ')
            
            user_choice = int(input('Choose Any Option: '))
            
            
            if user_choice == 1:
                while True:
                    try:
                        xpns = int(input('Enter Any Expenses: '))
                    except ValueError:
                        print('enter digit amount')
                        continue
                    func_1= add_expenses(xpns)
                    print (func_1)
                    ex = input('leave module?(y/n)')
                    if ex == 'y':
                        break
                    elif ex == 'n':
                        continue
                
            elif user_choice == 2:
                
                print('type exit to leave')
                cat = input ('which expense do you want to remove?(f/t/s/b): ')
                
                if cat not in ['food','transport','shopping','bill','exit']:
                    print('invalid category')
                elif cat == 'exit':
                    break
                try:
                    ind = int(input('Enter expense index value: '))
                    del_expenses(cat,ind)
                except ValueError:
                    print('enter valid value')
                    continue
                
            elif user_choice == 3:
                
                total = (sum(foods)+sum(transports)+sum(shoppings)+sum(bills))
                print(f'Your total is = {total}')
                break
            elif user_choice == 4:
                
                h_l = input('show largest(L) or smallest expense(S)?: ')
                func_3 = minmax_expenses(h_l)
                print(func_3)
                break
            
            elif user_choice == 5:
                if foods or transports or shoppings or bills:
                    
                    total_2 = (sum(foods)+ sum(transports)+ sum(shoppings)+sum(bills))
                    count = (
                    len(foods)
                    + len(transports)
                    + len(shoppings)
                    + len(bills))
                    avg = total_2/count
                    print(f'average expense is = {avg}')
                    break
                else:
                    
                    print('nothing to average')
                    
            elif user_choice == 6:
                
                print ('exited expense tracker successfully')
                break
                
            else:
                
                print('invalid choice!')
    if program == 6 or program == 7 :
        
            print('coming soon!')
            
    if program == 8:
        
        while True:
            print('*******************')
            print('ROCK PAPER SCISSOR')
            print('*******************')
            p_move = input('play the move: ')
            print('type quit to stop playing')
            dice = random.randint(1,3)
            c_move = str(dice)
            
            if p_move == "quit":
                print('thanks for playing')
                print('your total draws:' +str(draws) , end="")
                print('your total wins:' + str(wins))
                print('your total losses:' + str(losses))
                break
            if c_move == '1':
                print('rock')
                if c_move == '1' and p_move == 'rock':
                    draws+=1
                    print('draw' )
                elif c_move == '1' and p_move == 'paper':
                    wins+=1
                    print('you won')
                elif c_move == '1' and p_move == 'scissors':
                    losses+=1
                    print('you lost')
            elif c_move == '2':
                print('paper')
                if c_move == '2' and p_move == 'paper':
                    draws += 1
                    print('draw')
                elif c_move == '2' and p_move == 'rock':
                    losses += 1
                    print('you lost')
                elif c_move == '2' and p_move == 'scissors':
                    print('you won')
                    wins += 1
            elif c_move == '3':
                print('scissors')
                if c_move  == '3' and p_move == 'scissors':
                    draws += 1
                    print('draw')
                elif c_move == '3' and p_move == 'rock':
                    wins += 1
                    print('you won')
                elif c_move == '3' and p_move == 'paper':
                    losses += 1
                    print('you lost')
            
    if program == 9 or program == 10:
        print('features not available yet')                
    if program == 11:
        print('terminal os terimnated')
        sys.exit()
