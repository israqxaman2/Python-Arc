import random 
best = None
print("This is a number guessing game.")
while True:
    secret_number = random.randint(1, 100)
    attempts = 0 
    limit = 7 
    won = False
    while attempts < limit:
        guess = input("Enter a number from 1 to 100: ")
        if not guess.isdigit():
            print("This is not a number. Try again!")
            continue
        guess = int(guess)
        if guess < 1 or guess > 100:
            print("Choose between 1 and 100")
            continue
        if 1<= guess <= 100:
            attempts += 1
        if guess == secret_number:
            print("Yay! You Won the game!:)")
            won = True
            break
        elif guess < secret_number :
            print("Too Low!:(")
            print(f"You have {limit - attempts} attempts left.")
        elif guess > secret_number :
            print("Too High!:(")
            print(f"You have {limit - attempts} attempts left.")
    if won:
        if best is None or attempts < best :
            best = attempts
            print(f"Best score so far: {best} attempts")
    else: 
        print("You have lost the game!\n " \
        "The secret number was", secret_number)

    again = input("Play again? (y/n): ").lower().strip()
    if again != "y":
        break
