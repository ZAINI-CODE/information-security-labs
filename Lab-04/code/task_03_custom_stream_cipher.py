# TASK 3: DESIGN YOUR OWN STREAM CIPHER

import hashlib

def generate_keystream(key, nonce, length):
    seed = hashlib.sha256(key + nonce).digest()
    state = int.from_bytes(seed[:4], "big")

    keystream = []

    # Linear Congruential Generator (LCG)
    a = 1664525
    c = 1013904223
    m = 2**32

    for i in range(length):
        state = (a * state + c) % m
        keystream.append((state >> 16) & 0xFF)

    return bytes(keystream)

def custom_cipher(data, key, nonce):
    stream = generate_keystream(key, nonce, len(data))
    return bytes(a ^ b for a, b in zip(data, stream))

# Original message
message = b"Information Security Lab"

key = b"MySecretKey"
nonce = b"UniqueNonce123"

# Encryption
ciphertext = custom_cipher(message, key, nonce)

print("Original Message:", message.decode())
print("Encrypted Ciphertext:", ciphertext.hex())

# Decryption
decrypted = custom_cipher(ciphertext, key, nonce)

print("Decrypted Message:", decrypted.decode())
