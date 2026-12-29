# --- Game Introduction ---
# \n creates a new line so the text prints neatly on two separate lines
print("Welcome to Treasure Island!\nYour mission is to find the treasure.")

# Tracks whether the player has lost (True) or is still alive (False)
game_over = False

# --- Stage 1: The Crossroad ---
# .lower() normalizes casing ("LEFT" -> "left")
# .strip() removes accidental leading/trailing spaces
answer = input("You're at a crossroad, where do you want to go? Type 'left' or 'right': ").lower().strip()

if answer == "right":
    game_over = True
    print("You fell into a hole! Game Over!")

elif answer == "left":
    # --- Stage 2: The Lake ---
    # Only 'wait' keeps the player alive; 'swim' or anything else is Game Over
    answer = input("You come to a lake. Do you want to 'swim' or 'wait'? ").lower().strip()

    if answer == "wait":
        # --- Stage 3: The Doors ---
        answer = input("Which door do you choose? 'blue', 'yellow', or 'red'?: ").lower().strip()

        if answer == "yellow":
            # Winning branch: game_over stays False
            print("You found the treasure! You Win!")
        elif answer == "blue":
            game_over = True
            print("Eaten by beasts! Game Over!")
        elif answer == "red":
            game_over = True
            print("Burned by fire! Game Over!")
        else:
            # Any unexpected door input ends the game
            game_over = True
            print("Invalid choice. Game Over!")
    else:
        # Covers 'swim', empty input (""), and any other invalid text
        game_over = True
        print("Attacked by a trout! Game Over!")

else:
    # Any answer other than 'left' or 'right' ends the game
    game_over = True
    print("Invalid choice. Game Over!")