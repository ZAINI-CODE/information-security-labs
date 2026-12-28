import secrets

p = 257
g = 3

x = secrets.randbelow(p - 2) + 1
y = pow(g, x, p)

print("Prime p:", p)
print("Generator g:", g)
print("Private key x:", x)
print("Public key y:", y)

message = "SECTOR-7G: MOVE AT 0300 HRS"

def encrypt_character(m):
    k = secrets.randbelow(p - 2) + 1
    c1 = pow(g, k, p)
    shared_secret = pow(y, k, p)
    c2 = (m * shared_secret) % p
    return (c1, c2)

# Encrypt the message
ciphertext = []

for character in message:
    ciphertext.append(encrypt_character(ord(character)))

print("\nOriginal message:", message)
print("Ciphertext pairs:")

for pair in ciphertext:
    print(pair)

def decrypt_character(c1, c2):
    shared_secret = pow(c1, x, p)
    inverse = pow(shared_secret, -1, p)
    m = (c2 * inverse) % p
    return chr(m)

decrypted_message = ""

for c1, c2 in ciphertext:
    decrypted_message += decrypt_character(c1, c2)

print("\nDecrypted message:", decrypted_message)
print("Decryption successful:", decrypted_message == message)
