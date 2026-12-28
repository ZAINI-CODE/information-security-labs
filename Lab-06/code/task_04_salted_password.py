import hashlib
import os
import hmac

def hash_password(password):
    salt = os.urandom(16)

    password_hash = hashlib.pbkdf2_hmac(
        'sha256',
        password.encode(),
        salt,
        100000
    )

    return salt, password_hash

def verify_password(entered_password, salt, stored_hash):
    new_hash = hashlib.pbkdf2_hmac(
        'sha256',
        entered_password.encode(),
        salt,
        100000
    )

    return hmac.compare_digest(new_hash, stored_hash)

password = input("Create a password: ")

salt, stored_hash = hash_password(password)

print("Generated Salt:", salt.hex())
print("Stored Password Hash:", stored_hash.hex())

entered_password = input("Enter password for verification: ")

if verify_password(entered_password, salt, stored_hash):
    print("Password verified successfully!")
else:
    print("Password verification failed!")
