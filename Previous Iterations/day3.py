import random

# Name of Game
GN = "null"

# Total Attempts
totalA= 5

# Used attempts
usedA = 0

# Is Treasure Found
found = False

# Create attempts_history with five storage positions initialized to zero
attempts_history = [0,0,0,0,0]

# Where the treasure is hidden
hidingPlace = random.randint(1,20)
# print("Test:",hidingPlace)

print("Welcome to the Treasure Hunt Game!")
print("Find the hidden treasure between 1 and 20")
def history():
    if(usedA == 0):
        print("No attempts")
    else:
        for i in range(usedA):
            print("Attempt",i+1,":",attempts_history[i])

try:
    while(usedA < totalA):
        try:
            playerVal = (input("Enter a location: "))
        except(ValueError):
            print("Please enter a valid response.")
            continue
        if(playerVal == "history"):
            history()
            continue

        else:
            try:
                choice = int(playerVal)
            except(ValueError):
                print("Please enter a valid response.")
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
        attempts_history[usedA-1] = choice
        print(attempts_history[usedA-1])
        print("Remaining attempts:",totalA-usedA)
        print("")
    if(found):
        print("Congratulations! You found the treasure!")
        print("It took you",usedA,"attempts")
    else:
        print("Game Over")
        print("It was at",hidingPlace)

finally:
    print("GAME STATISTICS")
    print("Total attempts allowed: 5")
    print("Total attempts used:",totalA)
    print("Unused attempts:",totalA-usedA)
    print("Percentage used: ",((usedA/totalA)*100),"%")
    print("Thank you for playing")
