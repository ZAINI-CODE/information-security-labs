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

# Generate public key
public_key = private_key.public_key()

print("RSA Private and Public Keys Generated Successfully!")

# User information
subject = x509.Name([
    x509.NameAttribute(NameOID.COUNTRY_NAME, "PK"),
    x509.NameAttribute(
        NameOID.ORGANIZATION_NAME,
        "Lahore Garrison University"
    ),
    x509.NameAttribute(NameOID.COMMON_NAME, "Muhammad Zain")
])

# Generate Certificate Signing Request (CSR)
csr = (
    x509.CertificateSigningRequestBuilder()
    .subject_name(subject)
    .sign(private_key, hashes.SHA256())
)

print("\nCertificate Signing Request (CSR) Generated!")
print("CSR Subject:", csr.subject)
print("CSR Signature Valid:", csr.is_signature_valid)

# Generate self-signed X.509 certificate
now = datetime.now(timezone.utc)

certificate = (
    x509.CertificateBuilder()
    .subject_name(csr.subject)
    .issuer_name(csr.subject)
    .public_key(csr.public_key())
    .serial_number(x509.random_serial_number())
    .not_valid_before(now - timedelta(minutes=1))
    .not_valid_after(now + timedelta(days=365))
    .add_extension(
        x509.BasicConstraints(ca=False, path_length=None),
        critical=True
    )
    .sign(private_key, hashes.SHA256())
)

print("\nSelf-Signed X.509 Certificate Generated Successfully!")
print("Certificate Subject:", certificate.subject)
print("Serial Number:", certificate.serial_number)
print("Valid From:", certificate.not_valid_before_utc)
print("Valid Until:", certificate.not_valid_after_utc)
