def main():
    print("----Bill Splitter----")
    bill = get_number("Enter total bill amount: ")
    tip = get_percent("Enter tip percentage: ")
    people = get_people_count("Enter total number of people: ")
    charge = get_service("Is there a service charge? (yes/no): ")
    person, total, bill, tip, charge = calculate_split(bill, tip, people, charge)
    print_summary(bill, tip, charge, person, total)
def get_number(prompt):
    while True:
        number = input(prompt)
        try:
            number = float(number)
        except ValueError:
            print("Please enter a number like, 50 or 12.5!")
            continue
        if number <= 0:
            print("Enter a positive number.")
            continue
        return number
def get_percent(prompt):
    while True:
            percent = input(prompt)
            try:
                percent = float(percent)
            except ValueError:
                print("Please enter a number from 0 to 100!")
                continue
            if percent< 0 or percent > 100:
                print("Enter a percentage from 0 to 100!")
                continue
            return percent
def get_people_count(prompt):
    while True:
        people = input(prompt)

        if not people.isdigit():
            print("Please enter a whole number of at least 1.")
            continue
        people = int(people)

        if people < 1:
            print("Please enter a whole number of at least 1.")
            continue
        return people
def get_service(prompt):
    while True:
        service = input(prompt).strip().lower()
        if service != "yes" and service != "no":
            print("Please choose yes or no!")
        
        elif service == "yes":
            charge=input("Enter the service charge percentage (0–100): ")
            try:
                charge = float(charge)
            except ValueError:
                print("Please enter a number from 0 to 100!")
                continue
            if charge< 0 or charge > 100:
                print("Enter a percentage from 0 to 100!")
                continue
            return charge
        elif service == "no":
            return 0 
def calculate_split(bill, tip, people, charge):
    tip = bill * (tip / 100)
    charge = bill* (charge/100)
    total = bill + tip + charge 
    person = total / people
    return person, total, bill, tip, charge 
def print_summary(bill, tip, charge, person, total):
    print(f"Bill subtotal: ${bill:.2f} ")
    print(f"Tip: ${tip:.2f} ")
    print(f"Service charge: ${charge:.2f} ")
    print(f"Total bill: ${total:.2f} ")
    print(f"Each person pays: ${person:.2f} ")
main()