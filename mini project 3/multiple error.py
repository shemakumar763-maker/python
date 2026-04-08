Try:
num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))

print("choice operation: +, -, *, /")
op = input("enter operator:")
if op == '+':
        print(num1 + num2)
elif op == '-':
        print(num1 - num2)
elif op == '*':
        print(num1 * num2)
elif op == '/':
        print(num1 / num2)
else:
        print("Invalid operator")
except ValueError:
print("Invalid input. Please enter a valid number.")
except ZeroDivisionError:
print("Error: Division by zero is not allowed.")