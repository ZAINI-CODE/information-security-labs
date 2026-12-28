# TASK 2: XOR PROPERTY AND SALSA20

from salsa20 import XSalsa20_xor
from os import urandom

# Part A: Verify XOR property for letters a-z

key = 90

for char in "abcdefghijklmnopqrstuvwxyz":
    original = ord(char)
    encrypted = original ^ key
    decrypted = encrypted ^ key

    assert decrypted == original

print("XOR property verified for all letters a-z")

# Part B: Salsa20 encryption with different nonces

KEY = b'*secret**secret**secret**secret*'
message = b"IT'S A YELLOW SUBMARINE"

nonce1 = urandom(24)
nonce2 = urandom(24)

ciphertext1 = XSalsa20_xor(message, nonce1, KEY)
ciphertext2 = XSalsa20_xor(message, nonce2, KEY)

print("\nCiphertext 1:", ciphertext1.hex())
print("Ciphertext 2:", ciphertext2.hex())

print("Are ciphertexts different?", ciphertext1 != ciphertext2)

# Decryption using matching nonces
print("Decrypted 1:", XSalsa20_xor(ciphertext1, nonce1,
KEY).decode())
print("Decrypted 2:", XSalsa20_xor(ciphertext2, nonce2,
KEY).decode())
