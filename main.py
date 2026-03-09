# Write a Python program to create a calculator.
#  Create individual functions for different 
# operators - addition, subtraction, division,
#  multiplication and return the output value.
def times(a,b):
    print(a*b)
def divide(a,b):
    print(a/b)
def add(a,b):
    print(a+b)
def subtract(a,b):
    print(a-b)
a = int(input("enter first number: "))
b = int(input("enter second number: "))
operator = input("enter operation(x,/,+,-): ")

if operator == "x":
    times(a,b)
elif operator == "/":
    divide(a,b)
elif operator == "+":
    add(a,b)
elif operator == "-":
    subtract(a,b)
else:
    print("thats not an available opperator")