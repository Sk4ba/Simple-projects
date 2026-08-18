#RPG Player Name & Class Allocator
print("--- RPG CHARACTER CREATION ---")
name = input("Enter username: ")
length = len(name)
if length < 3 or length > 10:
    print("Name must be between 3 to 10 characters!")
    exit()
elif " " in name:
    print("Name must not contain any spaces!")
    exit()
elif not name.isalpha():
    print("Name must only contain the alphabet")
    exit()

user_class = input("Pick a class (Warrior, Mage, Rogue): ")
user_class = user_class.capitalize()
if not user_class[0] in ("W", "M", "R"):
    print("Unknown class!")
    exit()

weapon = "Staff" if user_class == "Mage" else "Sword"
name = name.capitalize()
if name[0] in ("A","E","I","O","U"):
    difficulty = "EASY"
else:
    difficulty = "HARD"
print("\n--- CHARACTER CREATED ---")
print(f"Name: {name}")
print(f"Class: {user_class}")
print(f"Starting Weapon: {weapon}")
print(f"Difficulty: {difficulty}")