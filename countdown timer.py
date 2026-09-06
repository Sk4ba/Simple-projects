import time

timer = int(input("How long would you like to set the timer (s): "))
for x in range(timer, 0, -1):
    seconds = x % 60
    minutes = int(x / 60) % 60
    hours = int(x / 3600) #there are 3600 seconds in an hour
    print(f"{hours:02}:{minutes:02}:{seconds:02}")
    #added :02 so it will put 0 when the number is single
    time.sleep(1)

print("TIME'S UP!")