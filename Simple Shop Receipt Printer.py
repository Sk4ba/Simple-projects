#Simple shop receipt printer
#testing format specifiers

item1_name = "health_potion"
item1_price = 1250.5
item1_qty = 3

item2_name = "mana_elixir"
item2_price = 85.0
item2_qty = 12

item3_name = "revive_scroll"
item3_price = 5000.75
item3_qty = 1

#there will be no inputs. just pure testing on stuff

#getting the new values
total1 = item1_price * item1_qty
total2 = item2_price * item2_qty
total3 = item3_price * item3_qty
grand_total = total1 + total2 + total3

#setting their names
item1_name = item1_name.replace("_", " ").title()
item2_name = item2_name.replace("_", " ").title()
item3_name = item3_name.replace("_", " ").title()

print("====================================")
print("            ITEM RECEIPT")
print("====================================")
print(f"{item1_name:<15} {item1_qty:^5} $ {total1:>12,.2f}")
print(f"{item2_name:<15} {item2_qty:^5} $ {total2:>12,.2f}")
print(f"{item3_name:<15} {item3_qty:^5} $ {total3:>12,.2f}")
print(f"-" * 36) #I DID NOT KNOW U CAN DO THIS WHAAAAA
print(f"Grand Total: {'$':>10} {grand_total:>12,.2f}")
