import math
#Right Triangle Hypotenuse & Area Calculator

sideA = float(input("Enter side A: "))
if sideA < 1:
    print("Side lengths must be greater than 0!")
    exit()
sideB = float(input("Enter side B: "))
if sideB < 1:
    print("Side lengths must be greater than 0!")
    exit()

sideC = math.sqrt(pow(sideA, 2) + pow(sideB, 2))
Area = 0.5 * sideA * sideB

print(f"Hypotenuse: {round(sideC, 2)}")
print(f"Area: {round(Area, 2)}")