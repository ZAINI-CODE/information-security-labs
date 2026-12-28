# Q4: ECDSA Digital Signature Generation
import hashlib
from ecdsa import SigningKey, NIST256p

# Generate a private key
private_key = SigningKey.generate(curve=NIST256p)
public_key = private_key.verifying_key
# Message containing student name
message = b"Muhammad Zain - Information Security Lab 12"
# Generate digital signature
signature = private_key.sign(
    message,
    hashfunc=hashlib.sha256
)
print("Original Message:", message.decode())
print("Private Key:", private_key.to_string().hex())
print("Public Key:", public_key.to_string().hex())
print("Digital Signature:", signature.hex())
print("Signature Generated Successfully!")
