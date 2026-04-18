import random


secret_number = random.randint(1,20) #picks the randon number
print("i am thinking of a number between 1 and 20")
for gussess_taken in range (1,7): #gusses taken
    print("take a guess")
    guess = int(input("==")) # the number guess by the user

    if guess < secret_number :        #whole for loop
        print("your guess is to low")
    elif guess > secret_number:
        print("your guess is too high")
    else:
        break
if guess == secret_number : #out of the for loop
    print("you guess the right number", secret_number,"in ",gussess_taken)
else:
    print("nope.the number was ",secret_number)

