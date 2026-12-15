def check_location(treasure, location):
    distance = abs(treasure - location)

    if (distance == 0):
        print("")
    elif (distance <= 2):
        print("Hot! You are very close.")
    elif (distance <= 5):
        print("Warm! You are getting closer.")
    else:
        print("Cold! You are far away.")
    return distance