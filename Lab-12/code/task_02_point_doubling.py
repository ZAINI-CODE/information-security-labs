# Q2: Point Doubling

p = 17
a = 2
b = 2

def point_double(P):
    if P is None:
        return None

    x, y = P

    if y == 0:
        return None

    slope = ((3 * x**2 + a) * pow(2 * y, -1, p)) % p

    x3 = (slope**2 - 2 * x) % p
    y3 = (slope * (x - x3) - y) % p

    return (x3, y3)

P = (5, 1)

result = point_double(P)

print("Original Point:", P)
print("Doubled Point (2P):", result)
