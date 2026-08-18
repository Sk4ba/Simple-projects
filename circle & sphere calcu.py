import math
from fractions import Fraction
#Circle & Sphere Calculator

print("-- Circle & Sphere Calculator --")
print("1. Circle")
print("2. Sphere")
choose = int(input("Select an option (1 or 2): "))
if choose < 1 or choose > 2:
    print("Invalid option!")
    exit()
radius = float(input("Enter radius in cm: "))
if radius < 1:
    print("Radius must be higher than 0!")
    exit()

if choose == 1:
    Area = math.pi * pow(radius, 2)
    Circumference = 2 * math.pi * radius
    print(f"Area: {round(Area, 2)}cm^2")
    print(f"Circumference: {round(Circumference, 2)}cm")
else:
    Surface_Area = 4 * math.pi * pow(radius, 2)
    Volume = Fraction(4, 3 ) * math.pi * pow(radius, 3)
    print(f"Surface Area: {round(Surface_Area, 2)}cm^2")
    print(f"Volume: {round(Volume, 2)}cm^3")