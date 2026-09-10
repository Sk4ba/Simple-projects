#shopping cart program
#this mainly focuses on lists

foods = []
prices = []
total = 0

while True:
    print("---------------------------------")
    food = input("Enter a food to buy ('q' to quit): ")
    if food.lower() == "q":
        break

    else:
        price = float(input(f"Enter the price of a {food}: $"))
        foods.append(food)
        prices.append(price)

print("\n--- YOUR CART ---")
for food in foods:
    print(food, end=" ")

print()
for price in prices:
    total += price

print(f"Your cart total is: ${total}")