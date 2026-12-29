data = [(0, 0), (0, 1), (1, 0), (1, 1)]

ziel = 1
w1 = 0.0
w2 = 0.0
b = 0.0
lr = 0.1

def predict(x1, w1, x2, w2):
    summe = (x1 * w1) + (x2 * w2) + b
    if summe > 0.0:
        return 1 
    else:
        return 0


for x1, x2 in data:
    prediction = predict(x1, w1, x2, w2)
    errors = ziel - prediction


    w1 = w1 + lr * errors * x1
    w2 = w2 + lr * errors * x2
    b = b + lr * errors
    print(f"x1: {x1}, x2: {x2}, prediction: {prediction}, errors: {errors}")

print(f"w1:{w1}, w2: {w2} b: {b}")