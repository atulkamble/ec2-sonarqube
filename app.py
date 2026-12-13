import os
import sys
import hashlib
import random
import tempfile

# Vulnerability - Hardcoded credentials
username = "admin"
password = "Admin@123"
api_key = "example-secret-api-key"

# Code Smell - Unused global variable
unused_global = 500


# Duplication - Repeated logic
def addition(a, b):
    result = a + b
    print("First Number:", a)
    print("Second Number:", b)
    print("Result:", result)
    return result


def addition_duplicate(a, b):
    result = a + b
    print("First Number:", a)
    print("Second Number:", b)
    print("Result:", result)
    return result


# Code Smell - Unused variables
def calculate():
    x = 10
    y = 20
    unused_variable = 100
    unused_result = 200
    print(x + y)


# Code Smell - Unnecessary conditional statements
def check_number(n):
    if n > 0:
        return True
    else:
        return False


# Bug - Division by zero is not handled
def divide(a, b):
    return a / b


# Bug - Comparing a variable with itself
def compare_numbers(a, b):
    if a == a:
        return True
    return False


# Bug - Unreachable code
def get_message():
    return "Hello World"
    print("This will never execute")


# Bug - Mutable default argument
def add_item(item, items=[]):
    items.append(item)
    return items


# Security Hotspot - Weak hashing algorithm
def generate_hash(data):
    return hashlib.md5(data.encode()).hexdigest()


# Security Hotspot - Predictable random number
def generate_otp():
    return random.randint(1000, 9999)


# Security Hotspot - Insecure temporary filename
def create_temp_file():
    return tempfile.mktemp()


# Code Smell - Empty exception handling
def read_file():
    try:
        with open("data.txt", "r") as file:
            print(file.read())
    except Exception:
        pass


# Code Smell - Excessive nesting
def validate_user(age, active, verified, premium):
    if age >= 18:
        if active:
            if verified:
                if premium:
                    print("Premium User")
                else:
                    print("Normal User")
            else:
                print("Not Verified")
        else:
            print("Inactive User")
    else:
        print("Underage User")


# Code Smell - Magic numbers
def calculate_salary(salary):
    return salary + salary * 0.18 - salary * 0.12


# Code Smell - Too many parameters
def employee_details(a, b, c, d, e, f, g, h, i, j):
    print(a, b, c, d, e, f, g, h, i, j)


# Code Smell - Empty function
def future_feature():
    pass


# Duplication - Block 1
def process_student():
    name = "Atul"
    marks = 85
    total = 100
    percentage = (marks / total) * 100

    print("Student Report")
    print("--------------------")
    print("Name:", name)
    print("Marks:", marks)
    print("Total:", total)
    print("Percentage:", percentage)

    if percentage >= 90:
        print("Grade A")
    elif percentage >= 75:
        print("Grade B")
    elif percentage >= 60:
        print("Grade C")
    else:
        print("Grade D")

    print("--------------------")
    print("Report Generated")


# Duplication - Block 2
def process_student_duplicate():
    name = "Atul"
    marks = 85
    total = 100
    percentage = (marks / total) * 100

    print("Student Report")
    print("--------------------")
    print("Name:", name)
    print("Marks:", marks)
    print("Total:", total)
    print("Percentage:", percentage)

    if percentage >= 90:
        print("Grade A")
    elif percentage >= 75:
        print("Grade B")
    elif percentage >= 60:
        print("Grade C")
    else:
        print("Grade D")

    print("--------------------")
    print("Report Generated")


# Main Program
print(addition(10, 20))
print(addition_duplicate(10, 20))

calculate()

print(check_number(5))
print(divide(10, 2))
print(compare_numbers(10, 20))
print(get_message())

print(add_item("AWS"))
print(add_item("Azure"))

print(generate_hash("demo"))
print(generate_otp())

read_file()
validate_user(25, True, True, True)

print(calculate_salary(50000))

process_student()
process_student_duplicate()