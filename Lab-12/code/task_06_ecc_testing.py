# Q6: Testing ECC Operations and ECDSA

import hashlib
from ecdsa import SigningKey, NIST256p, BadSignatureError

# Elliptic curve parameters
p = 17
a = 2
b = 2

# Point Addition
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

# Point Doubling
def point_double(P):
    return point_add(P, P)

# Scalar Multiplication
def scalar_multiply(k, P):
    result = None
    current = P

    while k > 0:
        if k & 1:
            result = point_add(result, current)

        current = point_double(current)
        k >>= 1

    return result

# Test ECC operations
P = (5, 1)
Q = (6, 3)

print("----- ECC OPERATION TESTS -----")

addition = point_add(P, Q)
print("Point Addition:", addition)

doubling = point_double(P)
print("Point Doubling:", doubling)

multiplication = scalar_multiply(7, P)
print("Scalar Multiplication (7P):", multiplication)

# ECDSA Key Generation
print("\n----- ECDSA TESTS -----")

private_key = SigningKey.generate(curve=NIST256p)
public_key = private_key.verifying_key

message = b"Muhammad Zain - Information Security Lab 12"

# Generate signature
signature = private_key.sign(
    message,
    hashfunc=hashlib.sha256
)

print("Digital Signature Generated:", signature.hex())

# Test 1: Valid message and signature
try:
    public_key.verify(
        signature,
        message,
        hashfunc=hashlib.sha256
    )
    print("Valid Signature Test: PASSED")
except BadSignatureError:
    print("Valid Signature Test: FAILED")

# Test 2: Invalid message
wrong_message = b"Invalid message"

try:
    public_key.verify(
        signature,
        wrong_message,
        hashfunc=hashlib.sha256
    )
    print("Invalid Message Test: FAILED")
except BadSignatureError:
    print("Invalid Message Test: PASSED - Rejected")

# Test 3: Invalid signature
wrong_signature = bytearray(signature)
wrong_signature[0] ^= 1

try:
    public_key.verify(
        bytes(wrong_signature),
        message,
        hashfunc=hashlib.sha256
    )
    print("Invalid Signature Test: FAILED")
except BadSignatureError:
    print("Invalid Signature Test: PASSED - Rejected")
