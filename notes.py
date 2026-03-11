# Python program to demonstrate variables, conditions, loops, and functions

def greet(name):
    return f"Hello, {name}!"

names = ["Alice", "Bob", "Charlie"]

for name in names:
    message = greet(name)
    print(message)

age = 20

if age >= 18:
    print("You are eligible to vote.")
else:
    print("You are not eligible to vote.")

for i in range(1, 6):
    print("Number:", i)

print("Program finished successfully.")


# ===============================
# PYTHON BASIC NOTES (WITH CODE)
# ===============================

# Printing output
print("Welcome to Python")

# Variables
name = "Alice"
age = 20
height = 5.4

# Data types
print(type(name))    # str
print(type(age))     # int
print(type(height))  # float

# Conditional statements
if age >= 18:
    print("Adult")
else:
    print("Minor")

# List
fruits = ["apple", "banana", "mango"]
print(fruits)
print(fruits[0])     # Access first element

# Loop through list
for fruit in fruits:
    print(fruit)

# Function
def add(a, b):
    return a + b

result = add(5, 3)
print("Sum:", result)

# While loop
count = 1
while count <= 3:
    print("Count:", count)
    count += 1
    
    




"""
========================================================
PYTHON PROFESSIONAL NOTES – SINGLE FILE CHEAT SHEET
========================================================
Author: Notes for Python Developers
Purpose: Quick reference + learning guide
Python Version: 3.x
========================================================
"""

# ======================================================
# 1. BASICS
# ======================================================

# Print output
print("Hello, Python")

# Variables (dynamic typing)
x = 10              # int
y = 10.5            # float
name = "Python"     # str
is_active = True    # bool

# Type checking
print(type(x))

# ======================================================
# 2. OPERATORS
# ======================================================

# Arithmetic
a, b = 10, 3
print(a + b, a - b, a * b, a / b, a % b, a ** b)

# Comparison
print(a > b, a == b, a != b)

# Logical
print(a > 5 and b < 5)
print(a > 5 or b > 5)
print(not True)

# ======================================================
# 3. CONTROL FLOW
# ======================================================

# If-elif-else
num = 5
if num > 0:
    print("Positive")
elif num == 0:
    print("Zero")
else:
    print("Negative")

# Loops
for i in range(3):
    print(i)

count = 0
while count < 3:
    print(count)
    count += 1

# ======================================================
# 4. DATA STRUCTURES
# ======================================================

# List (mutable, ordered)
nums = [1, 2, 3]
nums.append(4)

# Tuple (immutable)
coords = (10, 20)

# Set (unique values)
unique_nums = {1, 2, 3, 3}

# Dictionary (key-value)
student = {"name": "Alex", "age": 21}

# Access
print(nums[0])
print(student["name"])

# ======================================================
# 5. FUNCTIONS
# ======================================================

def add(a: int, b: int) -> int:
    """Returns sum of two numbers"""
    return a + b

print(add(5, 7))

# Lambda
square = lambda x: x * x
print(square(4))

# ======================================================
# 6. ERROR HANDLING
# ======================================================

try:
    x = int("10")
except ValueError:
    print("Conversion error")
else:
    print("Success")
finally:
    print("Done")

# ======================================================
# 7. OBJECT-ORIENTED PROGRAMMING (OOP)
# ======================================================

class Person:
    def __init__(self, name, age):
        self.name = name      # instance variable
        self.age = age

    def greet(self):
        return f"Hello, my name is {self.name}"

# Inheritance
class Employee(Person):
    def __init__(self, name, age, emp_id):
        super().__init__(name, age)
        self.emp_id = emp_id

# Object creation
emp = Employee("John", 30, 101)
print(emp.greet())

# ======================================================
# 8. FILE HANDLING
# ======================================================

# Writing file
with open("sample.txt", "w") as f:
    f.write("Hello File")

# Reading file
with open("sample.txt", "r") as f:
    content = f.read()
    print(content)

# ======================================================
# 9. MODULES & PACKAGES
# ======================================================

import math
print(math.sqrt(16))

from datetime import datetime
print(datetime.now())

# ======================================================
# 10. LIST COMPREHENSIONS
# ======================================================

squares = [x*x for x in range(5)]
print(squares)

# ======================================================
# 11. GENERATORS
# ======================================================

def count_up(n):
    for i in range(n):
        yield i

for num in count_up(3):
    print(num)

# ======================================================
# 12. DECORATORS
# ======================================================

def my_decorator(func):
    def wrapper():
        print("Before function")
        func()
        print("After function")
    return wrapper

@my_decorator
def say_hi():
    print("Hi")

say_hi()

# ======================================================
# 13. MULTITHREADING
# ======================================================

from threading import Thread

def task():
    print("Running task")

t = Thread(target=task)
t.start()
t.join()

# ======================================================
# 14. BEST PRACTICES
# ======================================================

"""
- Follow PEP 8 style guide
- Use virtual environments
- Write docstrings
- Handle exceptions properly
- Prefer readability over cleverness
"""

print("Python Professional Notes Loaded Successfully")
