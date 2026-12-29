import time


my_time = int(input("Enter time in Seconds: "))
while my_time <= 0:
    my_time = int(input("Enter time in Seconds: "))
for i in reversed(range(0, my_time)):
   min = i // 60 % 60
   seconds = i % 60
   print(f"{min:02} minutes and {seconds:02} seconds left", end="\r")
   time.sleep(1)

print("Timer is done                                                                ")
input()