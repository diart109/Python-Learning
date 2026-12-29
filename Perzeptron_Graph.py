import matplotlib.pyplot as plt

w1, w2, b = 0.2, 0.1, -0.2

daten = [(0, 0, 0), (0, 1, 0), (1, 0, 0), (1, 1, 1)]

for x1, x2, ziel in daten:
    farbe = "green" if ziel == 1 else "red"
    plt.scatter(x1, x2, color=farbe, s=150)

x1_linie = [-0.2, 1.3]
x2_linie = [-(w1 * x + b) / w2 for x in x1_linie]

plt.plot(x1_linie, x2_linie, color="orange")

plt.xlim(-0.2, 1.3)
plt.ylim(-0.2, 1.3)
plt.xlabel("x1")
plt.ylabel("x2")
plt.title("Trennlinie des Perzeptrons")
plt.show()