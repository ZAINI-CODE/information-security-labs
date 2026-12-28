import hashlib
import random
import string

def generate_random_message(length=12):
    characters = string.ascii_letters + string.digits
    return ''.join(random.choice(characters) for _ in
range(length))

def sha256_collision_check(max_attempts=100000):
    seen_hashes = {}

    for attempt in range(1, max_attempts + 1):
        message = generate_random_message()

        hash_value = hashlib.sha256(message.encode()).hexdigest()

        if hash_value in seen_hashes and seen_hashes[hash_value] != message:
            print("Collision found!")
            print("Message 1:", seen_hashes[hash_value])
            print("Message 2:", message)
            print("SHA-256 Hash:", hash_value)
            print("Attempts:", attempt)
            return

        seen_hashes[hash_value] = message

    print("No collision found after", max_attempts, "attempts.")

sha256_collision_check()
