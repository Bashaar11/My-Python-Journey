secretNum = 3
guessCount = 0
guessLimit = 2

while guessCount <= guessLimit:
    guess = int(input("Guess the number from 1-5: "))
    guessCount += 1
    
    if guess == secretNum:
        print("You Won!")
        break
    else:
        continue
    
if guessCount + 1 >= guessLimit:
    print(f"You Lost! The secret number was '{secretNum}'")
elif guess == secretNum:
    print("")