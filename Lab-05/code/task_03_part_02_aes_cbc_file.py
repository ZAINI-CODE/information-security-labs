from Crypto.Cipher import AES
from Crypto.Util.Padding import pad
from Crypto.Random import get_random_bytes
import struct
import os

# File names
input_file = "original.txt"
encrypted_file = "encrypted.bin"
decrypted_file = "decrypted.txt"

CHUNK_SIZE = 64 * 1024

# Generate a random AES key and IV
key = get_random_bytes(16)
iv = get_random_bytes(16)

# Create a sample file if it does not exist
if not os.path.exists(input_file):
    with open(input_file, "wb") as f:
        f.write(b"Information Security Lab - AES File Encryption\n"
* 2000)

# Get original file size
file_size = os.path.getsize(input_file)

# Create AES cipher in CBC mode
cipher = AES.new(key, AES.MODE_CBC, iv)

# ---------------- FILE ENCRYPTION ----------------

with open(input_file, "rb") as source:
    with open(encrypted_file, "wb") as output:

        # Store original file size and IV in the header
        output.write(struct.pack(">Q", file_size))
        output.write(iv)

        chunk = source.read(CHUNK_SIZE)

        while len(chunk) == CHUNK_SIZE:
            next_chunk = source.read(CHUNK_SIZE)

            if not next_chunk:
                # Final chunk: apply padding
                output.write(cipher.encrypt(pad(chunk,
AES.block_size)))
                break

            # Encrypt complete non-final chunk
            output.write(cipher.encrypt(chunk))
            chunk = next_chunk

        else:
            # Handle final partial chunk or empty file
            output.write(cipher.encrypt(pad(chunk,
AES.block_size)))

print("File encrypted successfully!")
print("Original File Size:", file_size, "bytes")
print("AES Key:", key.hex())
print("Initialization Vector:", iv.hex())
print("Encrypted File:", encrypted_file)

# ---------------- FILE DECRYPTION ----------------

with open(encrypted_file, "rb") as source:

    # Read original file size and IV
    stored_size = struct.unpack(">Q", source.read(8))[0]
    stored_iv = source.read(16)

    decrypt_cipher = AES.new(key, AES.MODE_CBC, stored_iv)

    remaining = stored_size

    with open(decrypted_file, "wb") as output:

        while True:
            encrypted_chunk = source.read(CHUNK_SIZE)

            if not encrypted_chunk:
                break

            decrypted_chunk = decrypt_cipher.decrypt(encrypted_chunk)

            # Write only the original file bytes
            output.write(decrypted_chunk[:remaining])
            remaining -= min(len(decrypted_chunk), remaining)

# Verify restored file
with open(input_file, "rb") as original:
    original_data = original.read()

with open(decrypted_file, "rb") as restored:
    restored_data = restored.read()

print("\nFile decrypted successfully!")
print("Decrypted File:", decrypted_file)
print("Restored File Size:", os.path.getsize(decrypted_file),
"bytes")
print("File Restoration Successful:", original_data ==
restored_data)
