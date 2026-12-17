# calculator.py - simple calculator using functions

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
     if b == 0:
            return("Cannot divide by zero")
     return a / b

first = float(input("First number: "))
op = input("Operator (+ - * /): ")
second = float(input("Second number: "))

if op == "+":
    print(add(first, second))
elif op == "-":
    print(subtract(first, second))
elif op == "*":
    print(multiply(first, second))
elif op == "/":
    print(divide(first, second))
else:
    print("Unknown operator")
