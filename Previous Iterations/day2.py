import random

# Name of Game
GN = "null"

# Total Attempts
totalA= 5

# Used attempts
usedA = 0

# Is Treasure Found
found = False

# Where the treasure is hidden
hidingPlace = random.randint(1,20)
# print("Test:",hidingPlace)

print("Welcome to the Treasure Hunt Game!")
print("Find the hidden treasure between 1 and 20")

try:
    while(usedA < totalA):
        try:
            choice = int(input("Enter a location: "))
        except(ValueError):
            print("Please enter a valid integer")
            continue

        if(choice < 1 or choice > 20):
            print("You are",abs(choice-20),"off")
            continue

        distance = abs(hidingPlace - choice)

        if(distance == 0):
            print("")
            found = True
            usedA += 1
            break
        elif(distance <= 2):
            print("Hot! You are very close.")
        elif(distance <= 5):
            print("Warm! You are getting closer.")
        else:
            print("Cold! You are far away.")
        usedA += 1
        print("Remaining attempts:",totalA-usedA)
        print("")
    if(found):
        print("Congratulations! You found the treasure!")
        print("It took you",usedA,"attempts")
    else:
        print("Game Over")
        print("It was at",hidingPlace)

finally:
    print("game over")