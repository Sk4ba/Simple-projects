#GWA CALCULATOR
import math

print("-- GWA CALCULATOR -- \n Input your grades on the following:")
Subject1 = int(input("Subject 1: "))
Subject2 = int(input("Subject 2: "))
Subject3 = int(input("Subject 3: "))
Subject4 = int(input("Subject 4: "))
Subject5 = int(input("Subject 5: "))
Subject6 = int(input("Subject 6: "))
Subject7 = int(input("Subject 7: "))
Subject8 = int(input("Subject 8: "))

gwa = (Subject1 + Subject2 + Subject3 + Subject4 + Subject5 + Subject6 + Subject7 + Subject8) / 8


print(f"Your GWA is {gwa}")
if gwa < 75:
    print("REMARKS: FAILED")
else:
    print("REMARKS: PASSED")