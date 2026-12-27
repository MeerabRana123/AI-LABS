#Q3 — Guessing Game

number = 5

while True: # Infinite loop (keeps repeating forever until the user guesses the correct number)
    guess = int(input("Guess a number between 1 and 9: "))

    if guess == number:
        print("Well guessed!")
        break # stops the loop if the user guesses the correct number
    # break means immediately exit the loop, so the program will not ask for another guess after the user guesses correctly.