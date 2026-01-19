import random

number = random.randint(1, 100)

while True:

    try:
        guess = int(input("Make a guess: "))

        if guess > number:
            print("Too high")
        elif guess < number:
            print("Too low")
        else:
            print("Well done")
            break
    except ValueError:
        print("Not a valid number")
        

    

    
