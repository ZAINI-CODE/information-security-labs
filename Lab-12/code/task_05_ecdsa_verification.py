# Q5: ECDSA Digital Signature Verification

import hashlib
from ecdsa import SigningKey, NIST256p, BadSignatureError

# Generate keys
private_key = SigningKey.generate(curve=NIST256p)
public_key = private_key.verifying_key

# Original message
message = b"Muhammad Zain - Information Security Lab 12"

# Generate signature
signature = private_key.sign(
    message,
    hashfunc=hashlib.sha256
)

# Verify signature
try:
    public_key.verify(
        signature,
        message,
        hashfunc=hashlib.sha256
    )
    print("Signature Verification: SUCCESS")
except BadSignatureError:
    print("Signature Verification: FAILED")
