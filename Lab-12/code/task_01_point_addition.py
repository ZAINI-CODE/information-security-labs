# Q1: Point Addition on an Elliptic Curve
# Elliptic curve: y^2 = x^3 + ax + b (mod p)

p = 17
a = 2
b = 2

# Point addition
def point_add(P, Q):
    if P is None:
        return Q
    if Q is None:
        return P
    x1, y1 = P
    x2, y2 = Q
    if x1 == x2 and (y1 + y2) % p == 0:
        return None
    if P != Q:
        slope = ((y2 - y1) * pow(x2 - x1, -1, p)) % p
    else:
        slope = ((3 * x1**2 + a) * pow(2 * y1, -1, p)) % p

    x3 = (slope**2 - x1 - x2) % p
    y3 = (slope * (x1 - x3) - y1) % p
    return (x3, y3)

P = (5, 1)
Q = (6, 3)
result = point_add(P, Q)

print("Point P:", P)
print("Point Q:", Q)
print("P + Q:", result)
