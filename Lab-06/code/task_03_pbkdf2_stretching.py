import hashlib
import time

def measure_pbkdf2(password, iterations):
    start_time = time.perf_counter()

    derived_key = hashlib.pbkdf2_hmac(
        'sha256',
        password.encode(),
        b'Week06DemoSalt',
        iterations
    )

    end_time = time.perf_counter()
    elapsed_time = end_time - start_time

    print("Iterations:", iterations)
    print("Derived Hash:", derived_key.hex())
    print("Execution Time:", elapsed_time, "seconds")
    print()

password = input("Enter a password: ")

for count in [1000, 10000, 100000]:
    measure_pbkdf2(password, count)
