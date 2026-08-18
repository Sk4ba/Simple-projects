#RPG Damage & Crit Calculator
import math

base_attack = float(input("What is your base attack: "))
if base_attack < 1:
    print("Base attack must be higher than 0!")
    exit()
crit = input("Did you score a critical hit? (yes/no): ")
if crit == "yes":
    base_attack *= 1.5
elif crit == "no":
    pass
else:
    print("Not a valid answer!")
    exit()

defense = float(input("What is the enemy's defense: "))
if defense < 1:
    print("Enemy defense must be higher than 0!")
    exit()
final_damage = base_attack / (1 + (defense / 100))
final_damage = math.floor(final_damage)

print("\n -- Combat Analysis --")
print(f"Raw attack power: {round(base_attack, 2)}")
print(f"Final damage dealt: {final_damage}")
if final_damage >= 50:
    print("CRITICAL OVERKILL!!")
else:
    print("Solid hit!")