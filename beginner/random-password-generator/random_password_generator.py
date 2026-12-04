import random

letters = "abcdefghijklmnopqrstuvwxyz"
uppercase_letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
digits = "0123456789"
symbols = "!@#$%&*?"
min_length = 6
max_length = 16

while True:
    length = input("Enter the length of your password: ")
    if not length.isdigit():
        print("This is not a number! Try again.")
        continue
    length = int(length)
    if length < min_length :
        print("The password length is too short!")
        continue
    if length > max_length:
        print("The password length is too long!")
        continue

    use_digits = input("Include numbers? (y/n): ").lower()
    use_symbols = input("Include symbols? (y/n): ").lower()


    pool = letters + uppercase_letters
    if use_digits == "y":
        pool += digits
    if use_symbols == "y":
        pool += symbols

    password = ""
    for i in range(length):
        password = password + random.choice(pool)
    print("Your password: ", password)

    again = input("Make another? (y/n): ")
    if again != "y":
        print("See you later!")
        break
