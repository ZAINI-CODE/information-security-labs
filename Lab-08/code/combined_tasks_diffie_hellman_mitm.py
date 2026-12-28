# LAB 8: Diffie-Hellman Key Exchange and Man-in-the-Middle Attack
# Student name is used to generate reproducible private keys.
import hashlib
student_name = "Muhammad Zain"
# Public Diffie-Hellman parameters
p = 23
g = 5
# Generate a reproducible private key from the student's name and participant label
def generate_private_key(name, participant):
   text = name + "-" + participant
   digest = hashlib.sha256(text.encode()).digest()
   return int.from_bytes(digest, "big") % (p - 2) + 1
# Generate private keys
alice_private = generate_private_key(student_name, "Alice")
bob_private = generate_private_key(student_name, "Bob")
eve_private = generate_private_key(student_name, "Eve")
# Generate public keys
alice_public = pow(g, alice_private, p)
bob_public = pow(g, bob_private, p)
eve_public = pow(g, eve_private, p)
print("DIFFIE-HELLMAN KEY EXCHANGE")
print("---------------------------")
print("Prime (p):", p)
print("Base (g):", g)
print("Alice private key:", alice_private)
print("Bob private key:", bob_private)
print("Alice public key:", alice_public)
print("Bob public key:", bob_public)
alice_shared = pow(bob_public, alice_private, p)
bob_shared = pow(alice_public, bob_private, p)
print("\nQ1: NORMAL KEY EXCHANGE")
print("Alice shared secret:", alice_shared)
print("Bob shared secret:  ", bob_shared)
print("Keys match:", alice_shared == bob_shared)
alice_received = eve_public
bob_received = eve_public
print("\nQ2: MAN-IN-THE-MIDDLE ATTACK")
print("Eve private key:", eve_private)
print("Eve public key:", eve_public)
print("Public value Alice receives:", alice_received)
print("Public value Bob receives:  ", bob_received)
alice_eve_key = pow(alice_received, alice_private, p)
eve_alice_key = pow(alice_public, eve_private, p)
bob_eve_key = pow(bob_received, bob_private, p)
eve_bob_key = pow(bob_public, eve_private, p)
print("\nQ3: SEPARATE SHARED KEYS")
print("Alice's key with Eve:", alice_eve_key)
print("Eve's key with Alice:", eve_alice_key)
print("Bob's key with Eve:  ", bob_eve_key)
print("Eve's key with Bob:  ", eve_bob_key)
print("\nVERIFICATION USING STUDENT NAME:", student_name)
print("Alice-Eve keys match:", alice_eve_key == eve_alice_key)
print("Bob-Eve keys match:  ", bob_eve_key == eve_bob_key)
print("Alice-Eve and Bob-Eve keys are different:",
     alice_eve_key != bob_eve_key)
