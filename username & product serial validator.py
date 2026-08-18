#Username & Product Serial Validator
print("--- PRODUCT ACTIVATION ---")
username = input("Enter username: ")
length = len(username)
if length < 5 or length > 12:
    print("Username must be between 5-12 characters!")
    exit()
elif username.find(" ") != -1:
    print("Username must not contain any spaces!")
    exit()

key = input("Enter product key (KEY-XXXX-XXXX-XXXX-XXXX): ")
if key.find("KEY-") < 0:
    print("Product key must start with 'KEY-'")
    exit()

key = key[4:]
key = key.replace("-", "")
if len(key) != 16:
    print("Invalid product key!")
    exit()

username = username.lower()
username = username.capitalize()
masked_key = key[-4:]

tier = "PREMIUM" if username[0] in ("A", "S") else "STANDARD"

print("\n\n--- ACTIVATION SUCCESSFUL ---")
print(f"Welcome, {username}!")
print(f"Account tier: {tier}")
print(f"Activated key ending: {masked_key}")