# Q3: Scalar Multiplication Using Double-and-Add

p = 17
a = 2
b = 2

def point_add(P, Q):
    if P is None:
        return Q
    if Q is None:
        return P

    x1, y1 = P
    x2, y2 = Q

    if x1 == x2 and (y1 + y2) % p == 0:
        return None

    if P == Q:
        if y1 == 0:
            return None
        slope = ((3 * x1**2 + a) * pow(2 * y1, -1, p)) % p
    else:
        slope = ((y2 - y1) * pow(x2 - x1, -1, p)) % p

    x3 = (slope**2 - x1 - x2) % p
    y3 = (slope * (x1 - x3) - y1) % p
    return (x3, y3)

def scalar_multiply(k, P):
    result = None
    current = P

    while k > 0:
        if k & 1:
            result = point_add(result, current)

        current = point_add(current, current)
        k >>= 1
    return result
P = (5, 1)
k = 7

result = scalar_multiply(k, P)

print("Base Point:", P)
print("Scalar:", k)
print("Scalar Multiplication (7P):", result)
