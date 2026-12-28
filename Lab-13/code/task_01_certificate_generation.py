from cryptography import x509
from cryptography.x509.oid import NameOID
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import rsa
from datetime import datetime, timedelta, timezone
# Generate RSA private key
private_key = rsa.generate_private_key(
    public_exponent=65537,
    key_size=2048
)
# Get public key
public_key = private_key.public_key()
# User information
subject = issuer = x509.Name([
    x509.NameAttribute(NameOID.COUNTRY_NAME, "PK"),
    x509.NameAttribute(NameOID.ORGANIZATION_NAME, "Lahore Garrison University"),
    x509.NameAttribute(NameOID.COMMON_NAME, "Muhammad Zain")
])

# Create self-signed certificate
certificate = (
    x509.CertificateBuilder()
    .subject_name(subject)
    .issuer_name(issuer)
    .public_key(public_key)
    .serial_number(x509.random_serial_number())
    .not_valid_before(datetime.now(timezone.utc) -
timedelta(minutes=1))
    .not_valid_after(datetime.now(timezone.utc) +
timedelta(days=365))
    .sign(private_key, hashes.SHA256())
)
print("RSA Key Pair Generated Successfully!")
print("Self-Signed Certificate Created Successfully!")
print("Common Name:", certificate.subject.get_attributes_for_oid(
    NameOID.COMMON_NAME
)[0].value)
print("Serial Number:", certificate.serial_number)
print("Valid From:", certificate.not_valid_before_utc)
print("Valid Until:", certificate.not_valid_after_utc)
