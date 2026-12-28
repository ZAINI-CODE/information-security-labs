# LAB 11: RSA Public-Key Cryptosystem and PKI
# Student: Muhammad Zain
# Educational demonstration only. Do not use these small keys in production.
import math
STUDENT_NAME = "Muhammad Zain"
MESSAGE = "ROUTE-A: HOLD TRUCK 14 - " + STUDENT_NAME
def extended_gcd(a, b):
   """Return (gcd, x, y) such that a*x + b*y = gcd(a, b)."""
   if b == 0:
       return a, 1, 0
   gcd_value, x1, y1 = extended_gcd(b, a % b)
   return gcd_value, y1, x1 - (a // b) * y1
def modular_inverse(e, phi):
   """Find d such that (e*d) % phi == 1."""
   gcd_value, x, _ = extended_gcd(e, phi)
   if gcd_value != 1:
       raise ValueError("e must be coprime to phi.")
   return x % phi
def generate_keys(p, q, e):
   """Generate the RSA public and private keys from two distinct primes."""
   if p == q:
       raise ValueError("p and q must be distinct.")
   n = p * q
   phi = (p - 1) * (q - 1)
   if math.gcd(e, phi) != 1:
       raise ValueError("e must be coprime to phi.")
   d = modular_inverse(e, phi)
   return (e, n), (d, n), phi
def encrypt_message(message, public_key):
   """Encrypt each character using RSA: c = m^e mod n."""
   e, n = public_key
   encrypted = []
   for character in message:
       m = ord(character)
       if m >= n:
           raise ValueError("RSA modulus must be larger than each character code.")
       encrypted.append(pow(m, e, n))
   return encrypted
def decrypt_message(ciphertext, private_key):
   """Decrypt each character using RSA: m = c^d mod n."""
   d, n = private_key
   return "".join(chr(pow(value, d, n)) for value in ciphertext)
def factor_small_modulus(n):
   """Trial division: suitable only for demonstrating tiny RSA moduli."""
   for divisor in range(2, math.isqrt(n) + 1):
       if n % divisor == 0:
           return divisor, n // divisor
   raise ValueError("No non-trivial factor found.")
p = 1009
q = 1013
e = 65537
public_key, private_key, phi = generate_keys(p, q, e)
ciphertext = encrypt_message(MESSAGE, public_key)
recovered_message = decrypt_message(ciphertext, private_key)
print("TASK 1: RSA KEY GENERATION, ENCRYPTION AND DECRYPTION")
print("Student name:", STUDENT_NAME)
print("Dispatch message:", MESSAGE)
print("p =", p, "| q =", q)
print("n =", public_key[1])
print("phi(n) =", phi)
print("Public key (e, n):", public_key)
print("Private key (d, n):", private_key)
print("Ciphertext:", ciphertext)
print("Decrypted message:", recovered_message)
print("Decryption successful:", recovered_message == MESSAGE)
small_p = 17
small_q = 19
small_e = 5
small_public, small_private, small_phi = generate_keys(
   small_p, small_q, small_e
)
small_ciphertext = encrypt_message(MESSAGE, small_public)
attacker_p, attacker_q = factor_small_modulus(small_public[1])
attacker_phi = (attacker_p - 1) * (attacker_q - 1)
attacker_d = modular_inverse(small_e, attacker_phi)
attacker_private_key = (attacker_d, small_public[1])
attacker_plaintext = decrypt_message(small_ciphertext, attacker_private_key)
print("\\nTASK 2: SMALL-PRIME FACTORIZATION ATTACK")
print("Small public key (e, n):", small_public)
print("Intercepted ciphertext:", small_ciphertext)
print("Attacker factors n into p =", attacker_p, "and q =", attacker_q)
print("Recovered phi(n) =", attacker_phi)
print("Recovered private key (d, n):", attacker_private_key)
print("Unauthorized decryption:", attacker_plaintext)
print("Attack successful:", attacker_plaintext == MESSAGE)
print("\\nTASK 3: ROLE OF PKI")
print("PKI uses trusted Certificate Authorities (CAs) to issue digital certificates.")
print("The receiver validates the certificate, identity, validity period, and CA signature.")
print("This helps confirm that the public key belongs to the intended organization.")
