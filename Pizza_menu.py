print("Welcome to Python Pizza Deliveries!")
size = input("What size pizza do you want? S, M or L: ")
pepperoni = input("Do you want pepperoni on your pizza? Y or N: ")
extra_cheese = input("Do you want extra cheese? Y or N: ")

price = 0

#Price of the size of pizza
if size == "s":
    price += 15
elif size == "m":
    price += 20
elif size == "l":
    price += 25
else:
    print("You entered the wrong size!")

#Price for toppings
if pepperoni == "y":
    if size == "s":
        price += 2
    else:
        price += 3

if extra_cheese == "y":
    price += 1

print(f"Your final bill is: ${price}.")
