# Define get_location() with the history list and attempts used as parameters.
# Collect input, display history, and validate input.
# Return a valid integer or None for invalid input or history.

def get_location(attempts_history,attempts_used):

    if (attempts_used < 5):
        try:
            playerVal = input("Enter a location: ")
        except(ValueError):
            print("Please enter a valid response.")
            #continue
        if (playerVal == "history"):
            if (attempts_used == 0):
                print("No attempts")
            else:
                for i in range(attempts_used):
                    print("Attempt", i + 1, ":", attempts_history[i])
            #break
        else:
            try:
                playerVal = int(playerVal)
            except(ValueError):
                print("Please enter a valid response.")
                #continue

        return (playerVal)