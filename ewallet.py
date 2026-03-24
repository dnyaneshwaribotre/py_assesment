def add_money(balance):
    try:
        amount = float(input("Enter amount to add: ₹"))
        
        if amount <= 0:
            print("❌ Amount must be greater than 0.")
            return balance
        
        balance += amount
        print(f"✅ ₹{amount} added successfully.")
        return balance

    except ValueError:
        print("❌ Invalid input! Please enter a number.")
        return balance


def spend_money(balance):
    try:
        amount = float(input("Enter amount to spend: ₹"))
        
        if amount <= 0:
            print("❌ Amount must be greater than 0.")
            return balance
        
        if amount > balance:
            print("❌ Insufficient balance.")
            return balance
        
        balance -= amount
        print(f"💸 ₹{amount} spent successfully.")
        return balance

    except ValueError:
        print("❌ Invalid input! Please enter a number.")
        return balance


def show_balance(balance):
    print(f"💰 Current Balance: ₹{balance}")


def main():
    wallet_balance = 50000

    while True:
        print("\n--- E-Wallet Menu ---")
        print("1. Add Money")
        print("2. Spend Money")
        print("3. Check Balance")
        print("4. Exit")

        choice = input("Enter choice: ").lower()

        if choice in ["1", "add", "add money"]:
            wallet_balance = add_money(wallet_balance)
            show_balance(wallet_balance)

        elif choice in ["2", "spend", "spend money"]:
            wallet_balance = spend_money(wallet_balance)
            show_balance(wallet_balance)

        elif choice in ["3", "check", "check balance"]:
            show_balance(wallet_balance)

        elif choice in ["4", "exit"]:
            print("👋 Exiting E-Wallet. Thank you!")
            break

        else:
            print("❌ Invalid choice. Please try again.")


# Run program
main()


# SECTION A


# *1. What is a function in Python? Write the syntax of a user-defined function.**
    # A function in Python is a block of reusable code that performs a specific task. 
    # It helps avoid repetition and makes code organized.
def function_name(parameters):
    # code block
  return value


# *2. What is the difference between a List and a Tuple?**
# Mutability
# List → Mutable (can be changed)
# Tuple → Immutable (cannot be changed)
# Syntax
# List → Uses square brackets [ ]
# Tuple → Uses parentheses ( )
# Performance
# List → Slower
# Tuple → Faster (because it is immutable)



# *3. Can a dictionary have duplicate keys? Explain.**
     # No
     # A dictionary cannot have duplicate keys.
     #  If duplicate keys are used, the last value overwrites the previous one.

# *4. How do you access elements inside a list? Give an example.**
    #  using index position

# *5. Write the syntax of a function that accepts unlimited arguments.**
  def function_name(*args):
    for i in args:
        print(i)



# SECTION C OUTPUT



#  *6. What will be the output?**

# ```python
# numbers = [10, 20, 30]
# numbers.append(40)
# print(numbers)
# output:=> [10, 20, 30, 40]


# *7. What is the output?**

# ```python
# t = (5, 10, 15)
# print(t[1])
# output:=> 10


# **8. Predict the output:**


# data = {"a": 1, "b": 2}
# data["b"] = 5
# print(data)
# output:=> {'a': 1, 'b': 5}


# **9. What will be printed?**


# def greet(name="Student"):
#     return "Hello " + name

# print(greet())
# print(greet("Raju"))
# output:=> Hello Student


# **10. Output?**


# def calc(a, b=5):
#     return a + b

# print(calc(10))
# print(calc(10, 20))
# output:=> 15


## **Section C – Write Code**

# *11. Write a Python program to:**

# - Accept a list of 5 numbers from the user
# - Print the largest and smallest number
numbers = []

for i in range(5):
    num = int(input("Enter number: "))
    numbers.append(num)

print("Largest number:", max(numbers))
print("Smallest number:", min(numbers))





#  *12. Write a function `square(n)` that returns the square of a number.
def square(n):
    return n ** 2
num = int(input("Enter a number: "))
print("Square is:", square(num))



#  *13. Create a tuple containing 6 city names.
    # Print the second and the last element.** 
cities = ("Delhi", "Mumbai", "Bangalore", "Chennai", "Kolkata", "Hyderabad")
print("Second city:", cities[1])
print("Last city:", cities[-1])



#  *14. Create a dictionary for a student with keys:
# `name`, `age`, `course`, `marks`.
# Print all keys and values separately.**
student = {
    "name": "Raju",
    "age": 20,
    "course": "Computer Science",
    "marks": 85
}
print("Keys:", student.keys())
print("Values:", student.values())


#  *15. Write a function to count vowels in a string.
   # Take string input from the user.**
def count_vowels(s):
    vowels = "aeiouAEIOU"
    count = 0
    for char in s:
        if char in vowels:
            count += 1
    return count
input_string = input("Enter a string: ")
print("Number of vowels:", count_vowels(input_string))



##**Section D – Moderate Programs**

### **16. Write a program to add two numbers using a function that takes input inside the function.**
def add_numbers():
    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        return num1 + num2
    except ValueError:
        print("❌ Invalid input! Please enter numbers.")
        return None
result = add_numbers()
if result is not None:
    print("Sum is:", result)


### **17. Write a function `even_list(lst)` that returns a list of only even numbers from the given list.**
def even_list(lst):
    even_numbers = []
    for num in lst:
        if num % 2 == 0:
            even_numbers.append(num)
    return even_numbers
input_list = [1, 2, 3, 4, 5, 6]
print("Even numbers:", even_list(input_list))


### **18. Write a program to convert a list into a tuple and a tuple into a list.**
# List to Tuple
my_list = [1, 2, 3, 4, 5]
my_tuple = tuple(my_list)
print("Tuple:", my_tuple)
# Tuple to List
my_tuple2 = (10, 20, 30, 40, 50)
my_list2 = list(my_tuple2)
print("List:", my_list2)


### **19. Write a program that:**
# - Takes 3 key-value pairs from the user
# - Stores them in a dictionary
# - Prints the dictionary
my_dict = {}
for i in range(3):
    key = input("Enter key: ")
    value = input("Enter value: ")
    my_dict[key] = value
print("Dictionary:", my_dict)


### **20. Write a function that accepts unlimited numbers using `args` and returns the sum of all numbers.**
def sum_numbers(*args):
    total = 0
    for num in args:
        total += num
    return total
print("Sum of numbers:", sum_numbers(1, 2, 3, 4, 5))


## **Section E – Advanced (Application)**

### **21. Write a program to merge two dictionaries.**
dict1 = {"a": 1, "b": 2}
dict2 = {"c": 3, "d": 4}
merged_dict = {**dict1, **dict2}
print("Merged Dictionary:", merged_dict)

### **22. Write a program to remove duplicates from a list using a loop (not set).**
my_list = [1, 2, 3, 2, 4, 1, 5]
unique_list = []
for num in my_list:
    if num not in unique_list:
        unique_list.append(num)
print("List without duplicates:", unique_list)


### **23. Create a dictionary where keys = numbers from 1 to 5 and values = their squares.**
squares_dict = {i: i**2 for i in range(1, 6)}
print("Dictionary of squares:", squares_dict)


### **24. Write a menu-driven program for List operations:**
# 1. Append
# 2. Remove
# 3. Insert
# 4. Display
my_list = []
while True:
    print("\n--- List Operations Menu ---")
    print("1. Append")
    print("2. Remove")
    print("3. Insert")
    print("4. Display")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        try:
            num = int(input("Enter number to append: "))
            my_list.append(num)
            print(f"✅ {num} appended successfully.")
        except ValueError:
            print("❌ Invalid input! Please enter a number.")

    elif choice == "2":
        try:
            num = int(input("Enter number to remove: "))
            my_list.remove(num)
            print(f"✅ {num} removed successfully.")
        except ValueError:
            print("❌ Invalid input! Please enter a number.")
        except ValueError:
            print("❌ Number not found in the list.")

    elif choice == "3":
        try:
            index = int(input("Enter index to insert at: "))
            num = int(input("Enter number to insert: "))
            my_list.insert(index, num)
            print(f"✅ {num} inserted at index {index} successfully.")
        except ValueError:
            print("❌ Invalid input! Please enter numbers.")

    elif choice == "4":
        print("Current List:", my_list)

    elif choice == "5":
        print("👋 Exiting List Operations. Thank you!")
        break

    else:
        print("❌ Invalid choice. Please try again.")

### *25. Build a mini calculator using functions: add, subtract, multiply, divide.

# Take user input to choose an operation.**
def add(a, b):
    return a + b
def subtract(a, b):
    return a - b
def multiply(a, b):
    return a * b
def divide(a, b):
    if b == 0:
        return "❌ Error: Division by zero is not allowed."
    return a / b
while True:
    print("\n--- Mini Calculator ---")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice in ["1", "add"]:
        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
            print("Result:", add(num1, num2))
        except ValueError:
            print("❌ Invalid input! Please enter numbers.")

    elif choice in ["2", "subtract"]:
        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
            print("Result:", subtract(num1, num2))
        except ValueError:
            print("❌ Invalid input! Please enter numbers.")

    elif choice in ["3", "multiply"]:
        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
            print("Result:", multiply(num1, num2))
        except ValueError:
            print("❌ Invalid input! Please enter numbers.")

    elif choice in ["4", "divide"]:
        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
            print("Result:", divide(num1, num2))
        except ValueError:
            print("❌ Invalid input! Please enter numbers.")

    elif choice in ["5", "exit"]:
        print("👋 Exiting Mini Calculator. Thank you!")
        break

    else:
        print("❌ Invalid choice. Please try again.")