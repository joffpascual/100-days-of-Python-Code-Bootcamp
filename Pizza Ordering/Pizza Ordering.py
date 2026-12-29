print("Welcome to Python Pizza Deliveries!")
size = input("What size of pizza do you want? Type S = Small, M = Medium or L = Large : ")
pepperoni = input("Do you want pepperoni on your pizza? Type Y for yes and N for no : ")
extra_cheese = input("Do you want extra cheese? Type Y for yes and N for no : ")

# Small Pizza = $15
# Medium Pizza = $20
# Large Pizza = $25
# Add pepperoni = +$2
# Add Cheese = +$5

bill = 0
add_pep = 2
cheese = 5
valid_size = True

# Base Pizza Size
if size == "S" or size == "s":
    bill = 15
elif size == "M" or size == "m":
    bill = 20
elif size == "L" or size == "l":
    bill = 25
else:
    valid_size = False
    print("Please select a valid size (S, M, or L).")

#Add-ons if size was valid
if valid_size:
    if pepperoni == "Y" or pepperoni == "y":
        bill = bill + add_pep
    elif pepperoni == "N" or pepperoni == "n":
        bill = bill + 0
    else:
        print("Invalid pepperoni choice; skipping pepperoni.")

    if extra_cheese == "Y" or extra_cheese == "y":
        bill = bill + cheese
    elif extra_cheese == "N" or extra_cheese == "n":
        bill = bill + 0
    else:
        print("Invalid cheese choice; skipping extra cheese.")

    print(f"Your final bill is: ${bill}")