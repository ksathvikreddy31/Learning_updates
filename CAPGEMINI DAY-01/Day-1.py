#1.prime number (recursive check)
def prime(n, i):
    if n <= 1:
        return False
    if i == n:
        return True
    if n % i == 0:
        return False
    return prime(n, i + 1)

num = int(input())
print("Prime" if prime(num, 2) else "Not Prime")

#2.CLI Calculator
def add(a, b):
    return a + b

def sub(a, b):
    return a - b

def mul(a, b):
    return a * b

def div(a, b):
    if b == 0:
        return "Error"
    return a / b

def mod(a, b):
    return a % b


while True:
    print("\nCalculator")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Modulus")
    print("6. Exit")

    ch = input("Enter a number (1-6): ")

    if ch == "6":
        print("Calculator exited.")
        break

    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))

    if ch == "1":
        print("Result:", add(a, b))
    elif ch == "2":
        print("Result:", sub(a, b))
    elif ch == "3":
        print("Result:", mul(a, b))
    elif ch == "4":
        print("Result:", div(a, b))
    elif ch == "5":
        print("Result:", mod(a, b))
    else:
        print("Invalid choice")

#3.UserForm Validator
email=input("enter the mail :")
password=input("enter the password:")
name=input("Enter name:")
age=input("enter age:")
if '@' not in email:
    print("invalid mail")
elif len(password)<6:
    print("password is short")
elif not name.isalpha() and len(name)>2:
    print("enter name in characters and greater than 2 letters")
elif not age.isdigit() and age>0:
    print("enter age in numbers and greater than 0")
else:
    print("form submitted succesfully")

#4. sys.argv – print program name & arguments
import sys

print("prog name:", sys.argv[0])
for i in range(1, len(sys.argv)):
    print(f"arg{i}:", sys.argv[i])

#5. Script runs only if more than 2 arguments

import sys

if len(sys.argv) > 3:
    print("Running the program...")
    for i in range(1, len(sys.argv)):
        print(f"arg{i}:", sys.argv[i])
else:
    print("Not enough arguments! Need more than 2.")

#6.Backup a file
import shutil
import datetime
import os

source = r"C:\Users\ksath\OneDrive\Python\data.txt"

main_folder = r"C:\Users\ksath\OneDrive\Python\backup"

if not os.path.exists(main_folder):
    os.mkdir(main_folder)

timestamp = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
subfolder = f"{main_folder}/backup_{timestamp}"

os.mkdir(subfolder)

backup_file = f"{subfolder}/data_backup_{timestamp}.txt"

shutil.copy(source, backup_file)

print(f"Backup created at: {backup_file}")

#7. add and view the tasks

print("1. Add Task")
print("2. View Tasks")

choice = input("Enter your choice: ")

if choice == "1":
    task = input("Enter task: ")
    with open("tasks.txt", "a") as f:
        f.write(task + "\n")
    print("Task added")

elif choice == "2":
    try:
        with open("tasks.txt", "r") as f:
            print("Your tasks:")
            print(f.read())
    except FileNotFoundError:
        print("No tasks found")

else:
    print("Invalid choice")
 
