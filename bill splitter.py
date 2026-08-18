#bill splitter

print("--- Tip & Split Calculator ---")
bill = float(input("How much is the bill: $"))
tip = int(input("Tip percentage (ex: 10, 20..): "))
people = int(input("How many are splitting the bills: "))

tip /= 100
tip_amount = bill * tip
total = bill + tip_amount
split = total / people

print("\n--- Summary ---")
print(f"Tip amount: ${round(tip_amount, 2)}")
print(f"Total bill: ${round(total, 2)}")
print(f"Each person pays: ${round(split, 2)}")

if split >= 50:
    print("Thats a bit pricey!")