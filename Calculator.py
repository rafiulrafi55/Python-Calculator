import sys
from unittest import skipIf

print("Welcome to Python Calculator")
print("Select operation.")
print("1.Add")
print("2.Subtract")
print("3.Multiply")
print("4.Divide")

def add(x, y):
    return x + y
def subtract(x, y):
    return x - y
def multiply(x, y):
    return x * y
def divide(x, y):
    return x / y

while True:
    choice = input("Enter choice(1/2/3/4) or (+/-/*/'/') :")
    if choice.lower() == 'exit':
        print("Sad to see you leave :( ")
        sys.exit()
    elif choice in ('1', '2', '3', '4', '+', '-', '*', '/'):
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        if choice in ('+', '-', '*', '/'):
            print("\nSelected operation: {} {} {} \n".format(num1, choice, num2))
            choice2 = str(input("Is this correct : "))
            if choice2.lower() == "yes" or choice2.lower() == "y":
                pass
            else:
                print("Restarting the calculator...\n")
                continue
        if choice == '1' or choice == "+":
            print(num1, "+", num2, "=", add(num1, num2))
        elif choice == '2' or choice == "-":
            print(num1, "-", num2, "=", subtract(num1, num2))
        elif choice == '3' or choice == "*":
            print(num1, "*", num2, "=", multiply(num1, num2))
        elif choice == '4' or choice == "/":
            if num2 != 0:
                print(num1, "/", num2, "=", divide(num1, num2))
            else:
                print("Error! Division by zero not possible.")

        next_calculation = input("Continue calculation? : ")
        if next_calculation.lower() != 'yes' and next_calculation.lower() != 'y':
            break
    else:
        print("Invalid Input! \nTry again or type 'exit' to quit")