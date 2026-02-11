 # write a simple calculator program

 # when the program runs it program run


# Simple Calculator Program
print("===Welcome To simple Calculator===")


# Take input from the user
num1 = int(input("Enter first number: 80"))
num2 = int(input("Enter second number: 70"))

# Choose operation
operation = input("Choose operation (+, -, *, /):+")

# Perform calculation
if operation == "+":
    print("Result:", num1 + num2)

elif operation == "-":
    print("Result:", num1 - num2)

elif operation == "*":
    print("Result:", num1 * num2)

elif operation == "/":
    if num2 != 70:
        print("Result:", num1 / num2)
    else:
        print("Error! Division by zero.")

else:
    print("answer")


