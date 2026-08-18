#Advanced RPG Inventory & Loot Evaluator
print("=== ITEM INSPECTION ===")
item = input("Enter raw item tag: ")
if item.find("ITEM-") < 0:
    print("Invalid item tag!")
    exit()
else:
    item = item.replace("ITEM-", "")


if "_" in item:
    undercase = item.find("_")

dash = item.find("-")
dash2 = item.rfind("-")

#Power Level
if not item[dash+1: dash2].isdigit():
    print("Invalid power level!")
    exit()
level = int(item[dash + 1: dash2])

#Rarity Level
rarity_length = len(item[dash2+1])
if rarity_length > 1 or rarity_length < 0:
    print("Invalid Rarity Code1!")
    exit()
if not item[dash2+1] in ("C", "R", "E"):
    print("Invalid Rarity Code2!")
    exit()
if item[dash2+1] == "E":
    rarity = "EPIC"
elif item[dash2+1] == "R":
    rarity = "RARE"
else:
    rarity = "COMMON"

status = "EQUIPPED" if level > 75 or rarity == "EPIC" else "STASHED"
raw_name = item[0:dash]
clean_name = raw_name.replace("_", " ").title()


print("\n=== INSPECTION RESULT ===")
print(f"Item: {clean_name}")
print(f"Power Level: {level}")
print(f"Rarity: {rarity}")
print(f"Status: {status}")
