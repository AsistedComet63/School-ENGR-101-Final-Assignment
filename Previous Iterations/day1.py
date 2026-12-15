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

while(usedA < totalA):
    choice = int(input("Enter a location: "))
    distance = abs(hidingPlace - choice)

    if(distance == 0):
        print("Congratulations! You found the treasure!")
        found = True
        usedA += 5
        break
    elif(distance <= 2):
        print("Hot! You are very close.")
    elif(distance <= 5):
        print("Warm! You are getting closer.")
    else:
        print("Cold! You are far away.")
    usedA += 1

if(found == False):
    print("Treasure not found!")