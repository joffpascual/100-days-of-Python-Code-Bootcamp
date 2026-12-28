print("Welcome to tip calculator!")
total_bill = float(input("What was the total bill?"))
tip = float(input("How much tip would you like to give? 10, 12, or 15? (Percent): "))
people = float(input("How many people to split the bill?"))

t_bill = total_bill * (1 + tip / 100)

amount_per_people = round(t_bill / people)

print(f"Each person should pay: {amount_per_people} ")
