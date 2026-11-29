while True :
    menu = (input(" 1. Convert Kilograms to pounds \n" \
    " 2. Convert pounds to kilograms \n" \
    " 3. Show kilograms-to-pounds table \n" \
    " 4. Quit\n >"))
    if menu =="4":
        break
    elif menu == "1":
        conversion_num = int(input("How many conversions do you want? "))
        
        for count in range(conversion_num):
            weight = float(input("Enter your weight(Kg): "))
            converted = weight / 0.45359237
            print(f"You are {converted:.2f} Pounds")
    elif menu == "2":
        conversion_num = int(input("How many conversions do you want? "))
        
        for count in range(conversion_num):
            weight = float(input("Enter your weight(Lb): "))
            converted = weight * 0.45359237
            print(f"You are {converted:.2f} Kilograms")
    elif menu == "3":
        weights = input("Enter kilograms separated by commas (e.g. 1, 2, 5): ")
        weights = weights.split(",")
        for weight in weights:
            weight = float(weight)
            converted = weight / 0.45359237
            print(f"{weight:g} kilograms = {converted:.2f} pounds")
        next_step = input("Enter M to return to the menu or Q to quit: ").upper()
        if next_step == "Q":
            break
        elif next_step == "M":
            continue
        else:
            print("Please enter M or Q.")
    else:
        print("Please choose 1, 2, 3 or 4.")

    
    
    

    