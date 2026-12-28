import random
import string

def encode(text, key):
    if len(key) != len(text):
        print("Error: Key length must match text length.")
        return ""
    result = [""] * len(text)
    for i in range(len(text)):
        result[key[i]] = text[i]
    return "".join(result)

def decode(text, key):
    if len(key) != len(text):
        print("Error: Key length must match text length.")
        return ""
    result = [""] * len(text)
    for i in range(len(text)):
        result[i] = text[key[i]]
    return "".join(result)

def generate_key(length):
    key = list(range(length))
    random.shuffle(key)
    return key

def main():
    while True:
        print("\n--- Transposition Cipher ---")
        print("1. Encode")
        print("2. Decode")
        print("3. Generate Random Key")
        print("4. Exit")
        choice = input("Enter your choice: ")
        if choice == "1":
            text = input("Enter plaintext: ")
            key = generate_key(len(text))
            print("Generated Key:", key)
            print("Encrypted Text:", encode(text, key))
        elif choice == "2":
            text = input("Enter encrypted text: ")
            try:
                key = list(map(int, input(
                    "Enter key numbers separated by spaces: "
                ).split()))
                print("Decrypted Text:", decode(text, key))
            except ValueError:
                print("Invalid key. Enter numbers only.")
        elif choice == "3":
            length = int(input("Enter key length: "))
            if length < 0:
                print("Length cannot be negative.")
            else:
                print("Random Key:", generate_key(length))
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
