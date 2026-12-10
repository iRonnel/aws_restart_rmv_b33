#Working with Loops
import random

print("Welcome to Guess the Number!")
print("The rules is simple. I wil think of a number, and you will try to guess it.")

number = random.randint(1,10)
isGuessRight = False

while isGuessRight != True:
    guess = input("Guess a number between 1 and 10: ")
    if int(guess) == number:
        print("You guess {}. That is correct! You win!".format(guess))
        isGuessRight = True
    else:
        print("You guess {}. Sorry, that is not it. Try again.".format(guess))

#Informing the user about the script
print("Count to 10!")

#Writing the for loop
for x in range (0,11):
    print(x)