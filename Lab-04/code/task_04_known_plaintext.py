# Requires the custom stream cipher from Task 3.
from task_03_custom_stream_cipher import custom_cipher

# TASK 4: KNOWN-PLAINTEXT ATTACK

# Reuse the same key and nonce for both messages
key = b"MySecretKey"
nonce = b"UniqueNonce123"

# Known plaintext and target plaintext
known_message = b"Known message from Alice"
target_message = b"Secret dispatch from Bob"

# Encrypt both messages using the custom cipher
known_ciphertext = custom_cipher(known_message, key, nonce)
target_ciphertext = custom_cipher(target_message, key, nonce)

print("Known Ciphertext:", known_ciphertext.hex())
print("Target Ciphertext:", target_ciphertext.hex())
# Attacker knows the first plaintext and its ciphertext
# Recover the keystream
keystream = bytes(
    a ^ b for a, b in zip(known_ciphertext, known_message)
)
# Use recovered keystream to decrypt the target ciphertext
recovered_message = bytes(
    a ^ b for a, b in zip(target_ciphertext, keystream)
)
print("Recovered Target Message:", recovered_message.decode())
print("Attack Successful:", recovered_message == target_message)
