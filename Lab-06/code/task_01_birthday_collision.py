import hashlib
import random
import string

def generate_random_message(length=10):
    characters = string.ascii_letters + string.digits
    return ''.join(random.choice(characters) for _ in
range(length))

def birthday_attack(max_attempts=
10000):
    seen_hashes = {}

    for attempt in range(1, max_attempts + 1):
        message = generate_random_message()

        # Generate SHA-256 hash and truncate to 16 bits
        full_hash = hashlib.sha256(message.encode()).hexdigest()
        short_hash = full_hash[:4]

        if short_hash in seen_hashes and seen_hashes[short_hash] != message:
            print("Collision found!")
            print("Message 1:", seen_hashes[short_hash])
            print("Message 2:", message)
            print("Truncated 16-bit hash:", short_hash)
            print("Attempts:", attempt)
            return

        seen_hashes[short_hash] = message

    print("No collision found within maximum attempts.")

birthday_attack()
