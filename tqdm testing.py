import time
from tqdm import tqdm

#A friend introduced me to tqdm so I wanted to try it out.
while 1 == 1:
    user = input("Keep Loading? (y/n): ")

    if user == "y":
        print("=== Loading Screen ===")
        for i in tqdm(range(100), desc="Loading", colour="green"):
            time.sleep(0.06)

    elif user == "n":
        break

    else:
        print("Input can only be (y/n)!!\n")