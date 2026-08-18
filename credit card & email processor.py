#Secure Credit Card & Email Processor

print("--- Account Verification ---")
credit_number = input("Enter credit card number: ")
credit_number = credit_number.replace("-", "").replace(" ", "")

if len(credit_number) != 16:
    print("Card must contain exactly 16 characters!")
    exit()
elif not credit_number.isdigit():
    print("Invalid card number!")
    exit()

email = input("Enter email address: ")
if email.find("@gmail.com") < 1:
    print("Email must contain '@gmail.com'!")
    exit()
elif email.find(" ") != -1:
    print("Email must not contain any spaces!")
    exit()

print("\n\n--- Processed Info ---")
masked_card = credit_number[-4:]
print(f"XXXX-XXXX-XXXX-{masked_card}")

email1 = email.rfind("@")
masked_email = email[0:email1]
print(f"Hello, {masked_email.capitalize()}! Your card is verified.")