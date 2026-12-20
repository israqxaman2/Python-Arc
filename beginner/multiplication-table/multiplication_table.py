while True: 
    print("1. One Multiplication table\n" \
    "2. All tables from 1 to 10\n" \
    "3. Multiplication grid\n" \
    "4. Quit\n")
    choice = input("Enter your choice: ").strip() 

    if choice == "1":
        print("----One Multiplication Table----")
        number = input("Which number table: ").strip()
        limit = input("Limit of multiplication: ").strip()
        if not number.isdigit():
            print("Enter a whole number!😒")
            continue 
        if not limit.isdigit() or int(limit) < 0:
            print("Enter a whole number!😒")
            continue 
        number = int(number)
        limit = int(limit)
        for i in range(1,limit +1):
            print(f"{number} X {i} = {number * i}")
        print()    
    elif choice == "2":
        print("----All Tables From 1 to 10----")
        for number in range(1,11):
            for i in range(1,11):
                print(f"{number} X {i} = {number * i}")
            print()    
    elif choice == "3":
        print("----Multiplication Grid----")
        size = input("Enter grid size (1 to 20): ").strip()

        if not size.isdigit() or not 1<= int(size) <=20:
            print("Enter a whole number from 1 to 20")
            continue
        size = int(size)
        for row in range(1, size +1):
            for col in range(1, size +1):
                print(f"{row*col:4}", end="")
            print()
    elif choice == "4":
        print("GOODBYE!!")
        break 
    else: 
        print("Choose 1 to 4")
