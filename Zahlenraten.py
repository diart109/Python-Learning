import random
import time
YesOption = ("yes", "y", "yeah")
NoOption = ("no", "nope", "n")
while True:
    
      num1 = random.randint(1, 100)
      tries = 0

      while True:
         guess = int(input("Guess the number between 1 to 100: "))
         tries += 1
         if guess > num1:
           print("Guessed too high")
           print("\ntry again: ")
           print(f"U tried {tries} times")
           time.sleep(1) 
         elif guess < num1:
            print("Guessed too low")
            print("\ntry again: ")
            print(f"U tried {tries} times")
            time.sleep(1)
         elif guess == num1:
            print("U guessed right")
            print(f"U tried {tries} times")
            time.sleep(1)
            break
      while True:
         play_again = input("Want to play again?: ")

         if play_again.strip().lower() in YesOption:
            print("Alright lets go")
            time.sleep(2)
            break
         elif play_again.strip().lower() in NoOption:
            print("Alright see u next time!")
            time.sleep(2)
            exit()
         else:
            print("Error")
            time.sleep(2)