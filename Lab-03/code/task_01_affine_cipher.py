import math

def encrypt(text, a, b):
    result = ""
    for char in text.upper():
        if char.isalpha():
            p = ord(char) - ord('A')
            c = (a * p + b) % 26
            result += chr(c + ord('A'))
        else:
            result += char
    return result

def decrypt(text, a, b):
    if math.gcd(a, 26) != 1:
        return "Invalid key: A must be coprime with 26."
    inverse = next(
        i for i in range(26)
        if (a * i) % 26 == 1
    )
    result = ""
    for char in text.upper():
        if char.isalpha():
            c = ord(char) - ord('A')
            p = (inverse * (c - b)) % 26
            result += chr(p + ord('A'))
        else:
            result += char
    return result

a = 5
b = 8
plaintext = input("Enter plaintext: ")
encrypted = encrypt(plaintext, a, b)
print("Encrypted text:", encrypted)
decrypted = decrypt(encrypted, a, b)
print("Decrypted text:", decrypted)
