Betrag = int(input("Enter the amount of cents: "))

while Betrag <= 0:
    Betrag = int(input("Enter the amount of cents: "))

cents = [50, 20, 10, 5, 2, 1]

for num in cents:
    Anzahl = Betrag // num
    Betrag = Betrag % num
    if Anzahl > 0:
        print(f"x{Anzahl} {num}")

input()