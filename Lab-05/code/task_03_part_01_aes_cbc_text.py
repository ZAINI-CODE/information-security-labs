from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
from Crypto.Random import get_random_bytes

# Generate a random 16-byte AES key
key = get_random_bytes(16)

# Generate a random 16-byte Initialization Vector
iv = get_random_bytes(16)

# Original message
message = b"Information Security Lab - AES Encryption"

# Create AES cipher in CBC mode
cipher = AES.new(key, AES.MODE_CBC, iv)

# Apply padding
padded_message = pad(message, AES.block_size)

# Encrypt the message
ciphertext = cipher.encrypt(padded_message)

# Display encryption details
print("Original Message:", message.decode())
print("AES Key:", key.hex())
print("Initialization Vector:", iv.hex())
print("Encrypted Ciphertext:", ciphertext.hex())

# Create a new cipher object for decryption
decrypt_cipher = AES.new(key, AES.MODE_CBC, iv)

# Decrypt the ciphertext
decrypted_padded = decrypt_cipher.decrypt(ciphertext)
# Remove padding
decrypted_message = unpad(decrypted_padded, AES.block_size)
# Display decrypted message
print("Decrypted Message:", decrypted_message.decode())
print("Decryption Successful:", decrypted_message == message)
