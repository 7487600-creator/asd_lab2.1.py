import math

def f(x):
    return math.sqrt(x**2 + 9) / math.exp(0.1 * x)

def rectangle_method(a, b, h):
    n = int(round((b - a) / h))
    s = 0
    for i in range(n):
        s += f(a + i * h)
    return s * h

def trapezoid_method(a, b, h):
    n = int(round((b - a) / h))
    s = (f(a) + f(b)) / 2
    for i in range(1, n):
        s += f(a + i * h)
    return s * h

def simpson_method(a, b, h):
    n = int(round((b - a) / h))
    if n % 2 != 0:
        n += 1
        h = (b - a) / n
    
    s = f(a) + f(b)
    for i in range(1, n):
        if i % 2 == 0:
            s += 2 * f(a + i * h)
        else:
            s += 4 * f(a + i * h)
    return s * h / 3

if __name__ == "__main__":
    a = float(input("Введіть початок інтервалу (a): "))
    b = float(input("Введіть кінець інтервалу (b): "))
    h = float(input("Введіть крок (h): "))

    print(f"Метод прямокутників: {rectangle_method(a, b, h)}")
    print(f"Метод трапецій: {trapezoid_method(a, b, h)}")
    print(f"Метод Сімпсона: {simpson_method(a, b, h)}")
