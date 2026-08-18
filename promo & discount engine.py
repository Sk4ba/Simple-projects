#E-Commerce Promo & Discount Engine
print("=== CHECKOUT VALIDATOR ===")
cart_total = float(input("Enter cart total ($): "))
if cart_total < 1:
    print("Invalid order total!")
    exit()
promo = input("Enter promo code: ")
promo = promo.upper()
dash_check = promo.count("-")
if dash_check != 2:
    print("Invalid code format! -")
    exit()

dash1 = promo.find("-")
dash2 = promo.rfind("-")

type = promo[0:dash1]
code = promo[dash1+1:dash2]
minamount = promo[dash2+1:]
if not minamount.isdigit():
    print("Invalid promo code!")
    exit()
else:
    minamount = int(minamount)

if not type in ("VIP", "NEW"):
    print("Ineligible user tier!")
    exit()
elif minamount > cart_total:
    print("Cart total does not meet minimum spend!")
    exit()

discount_percentage = "20%" if type == "VIP" else "10%"
discount = cart_total *.20 if type == "VIP" else cart_total *.10
total = cart_total - discount
shipping_status = "FREE SHIPPING" if type == "VIP" or total >= 100 else "$5.00 SHIPPING"

print("\n=== RECEIPT SUMMARY ===")
print(f"Original total: ${cart_total:.2f}")
print(f"Tier: {type}")
print(f"Discount applied: {discount_percentage} (-${discount})")
print(f"Final total: ${total:.2f}")
print(f"Shipping: {shipping_status}")