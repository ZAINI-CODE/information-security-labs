import secrets

p = 257
g = 3

x = secrets.randbelow(p - 2) + 1
y = pow(g, x, p)

def encrypt_character(m, k):
    c1 = pow(g, k, p)
    shared_secret = pow(y, k, p)
    c2 = (m * shared_secret) % p
    return (c1, c2)

known_message = "ATTACK"
secret_message = "RETIRE"

k = secrets.randbelow(p - 2) + 1

known_ciphertext = [
    encrypt_character(ord(ch), k)
    for ch in known_message
]

secret_ciphertext = [
    encrypt_character(ord(ch), k)
    for ch in secret_message
]

print("Known message:", known_message)
print("Known ciphertext:", known_ciphertext)
print("Secret ciphertext:", secret_ciphertext)

recovered_message = ""

for i in range(len(known_message)):
    m1 = ord(known_message[i])

    c1, c2_known = known_ciphertext[i]
    c1_unknown, c2_unknown = secret_ciphertext[i]

    assert c1 == c1_unknown

    m1_inverse = pow(m1, -1, p)
    shared_secret = (c2_known * m1_inverse) % p

    shared_inverse = pow(shared_secret, -1, p)
    m2 = (c2_unknown * shared_inverse) % p

    recovered_message += chr(m2)

print("\nRecovered secret message:", recovered_message)
print("Attack successful:", recovered_message == secret_message)
