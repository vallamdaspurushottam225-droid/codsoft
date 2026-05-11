a = float(input("Enter first value: "))
b = float(input("Enter second value: "))

print("\nChoose Operation")
print("1.Add")
print("2.Subtract")
print("3.Multiply")
print("4.Divide")

option = input("Select option: ")

if option == "1":
    print("Answer =", a + b)

elif option == "2":
    print("Answer =", a - b)

elif option == "3":
    print("Answer =", a * b)

elif option == "4":
    if b != 0:
        print("Answer =", a / b)
    else:
        print("Cannot divide by zero")

else:
    print("Invalid Input")