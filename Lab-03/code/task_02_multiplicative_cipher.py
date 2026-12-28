import math

def encrypt(text, key):
    result = ""
    for char in text.upper():
        if char.isalpha():
            number = ord(char) - ord('A')
            encrypted = (number * key) % 26
            result += chr(encrypted + ord('A'))
        else:
            result += char
    return result

def decrypt(text, key):
    if math.gcd(key, 26) != 1:
        return "Invalid key: key must be coprime with 26."
    inverse = next(
        i for i in range(26)
        if (key * i) % 26 == 1
    )
    return encrypt(text, inverse)

def brute_force(ciphertext):
    print("\nBrute-force attack results:")
    for key in range(1, 26):
        if math.gcd(key, 26) == 1:
            print(f"Key {key}: {decrypt(ciphertext, key)}")

key = 7
plaintext = input("Enter plaintext: ")
ciphertext = encrypt(plaintext, key)
print("Encrypted text:", ciphertext)
decrypted = decrypt(ciphertext, key)
print("Decrypted text:", decrypted)
brute_force(ciphertext)
