#ticket price calculator
age = int(input("What is your age: "))

if age >= 60:
    ticket = 10
elif age <1:
    print("You haven't even been born yet!")
    quit()
elif age <= 11:
    ticket = 8
else:
    ticket = 15

student = input("Are you a student? (yes/no): ")
if student == "yes":
    ticket -= 2


amount_tickets = int(input("How many tickets: "))
total = ticket * amount_tickets

print(f"\nSingle ticket price: ${ticket}")

if amount_tickets >= 4:
    total -= 5
    print("Group discount applied: ($-5)!")

print(f"Total: ${total}")