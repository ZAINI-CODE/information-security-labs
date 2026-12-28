# TASK 1: ARC4 AND VERNAM CIPHER

# ---------------- ARC4 ----------------

def arc4crypt(data, key):
    x = 0
    box = list(range(256))

    # Key Scheduling Algorithm (KSA)
    for i in range(256):
        x = (x + box[i] + ord(key[i % len(key)])) % 256
        box[i], box[x] = box[x], box[i]

    # Pseudo-Random Generation Algorithm (PRGA)
    x = y = 0
    out = []

    for char in data:
        x = (x + 1) % 256
        y = (y + box[x]) % 256
        box[x], box[y] = box[y], box[x]

        k = box[(box[x] + box[y]) % 256]
        out.append(chr(ord(char) ^ k))

    return ''.join(out)

message = "Dive Dive Dive"
key = "SuperSecretKey!!"

ciphertext = arc4crypt(message, key)

print("ARC4 Ciphertext:", ciphertext.encode("latin-1").hex())
print("ARC4 Decrypted:", arc4crypt(ciphertext, key))

wrong_decryption = arc4crypt(ciphertext, "WrongKey")
print("ARC4 Wrong Key Output:",
wrong_decryption.encode("latin-1").hex())

# ---------------- VERNAM CIPHER ----------------

def VernamEncDec(text, key):
    result = ""
    ptr = 0

    for char in text:
        result += chr(ord(char) ^ ord(key[ptr]))
        ptr += 1

        if ptr == len(key):
            ptr = 0

    return result

message = "Cryptographic protocols"
key = "thisismykey12345"

ciphertext = VernamEncDec(message, key)

print("\nVernam Ciphertext:", ciphertext.encode("latin-1").hex())
print("Vernam Decrypted:", VernamEncDec(ciphertext, key))

wrong_decryption = VernamEncDec(ciphertext, "wrongkey")
print("Vernam Wrong Key Output:",
wrong_decryption.encode("latin-1").hex())
