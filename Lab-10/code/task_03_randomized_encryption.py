import secrets

# Public parameters
p = 257
g = 3

x = secrets.randbelow(p - 2) + 1
y = pow(g, x, p)

def encrypt_character(m):
    k = secrets.randbelow(p - 2) + 1

    c1 = pow(g, k, p)
    shared_secret = pow(y, k, p)
    c2 = (m * shared_secret) % p

    return (c1, c2)

def encrypt_message(message):
    ciphertext = []

    for character in message:
        ciphertext.append(encrypt_character(ord(character)))

    return ciphertext

def decrypt_message(ciphertext):
    plaintext = ""

    for c1, c2 in ciphertext:
        shared_secret = pow(c1, x, p)
        inverse = pow(shared_secret, -1, p)
        m = (c2 * inverse) % p
        plaintext += chr(m)

    return plaintext
message = "ATTACK AT DAWN"

ciphertext_1 = encrypt_message(message)
ciphertext_2 = encrypt_message(message)

print("Original message:", message)

print("\nFirst ciphertext:")
print(ciphertext_1)

print("\nSecond ciphertext:")
print(ciphertext_2)

decrypted_1 = decrypt_message(ciphertext_1)
decrypted_2 = decrypt_message(ciphertext_2)

print("\nFirst decrypted message:", decrypted_1)
print("Second decrypted message:", decrypted_2)

print("Both decryptions successful:",
      decrypted_1 == message and decrypted_2 == message)

print("Ciphertexts are different:",
      ciphertext_1 != ciphertext_2)
