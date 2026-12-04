
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")
print("5.modulus")
print("6.square root")
choice = int(input("Enter your choice: "))

if choice == 1:
    print("Result =", num1 + num2)

elif choice == 2:
    print("Result =", num1 - num2)

elif choice == 3:
    print("Result =", num1 * num2)

elif choice == 4:
    if num2 != 0:
        print("Result =", num1 / num2)
    else:
        print("Cannot divide by zero")
elif choice == 6:
    if num1 >= 0:
        print("result =",num1 ** 0.5)
    else:
        print("cannot calculate square root")
else:
    print("Invalid choice")
print("sivalela")

