print("----CALCULATOR----")
while True: 
    print("1. Addition \n" \
    "2. Subtraction \n" \
    "3. Multiplication \n" \
    "4. Division \n" \
    "5. Remainder \n" \
    "6. Quit")
    choice = int(input(("Enter Choice: ")))
    if choice == 6:
        print("THANK YOU FOR USING THIS CALCULATOR ❤️")
        break

    num1 = float(input("Enter 1st number: "))
    num2 =float(input("Enter 2nd number: "))

    match choice:
        case 1: 
            print("----ADDITION----")
            print(f"Sum: {num1 + num2}")
        case 2: 
            print("----SUBTRACTION----")
            print(f"Difference: {num1 - num2}")
        case 3: 
            print("----MULTIPLICATION----")
            print(f"Product: {num1 * num2}")
        case 4: 
            print("----DIVISION----")
            if num2 != 0: 
                print(f"Quotient: {num1 / num2}")
            else:
                print("Error: cannot divide by zero.")
        case 5: 
            print("----REMAINDER----")
            if num2 != 0: 
                print(f"Remainder: {num1 % num2}")
            else:
                print("Error: cannot divide by zero.")
        case _:
            print("Invalid choice, enter a number from 1 to 6.")


