from task_01_certificate_generation import rsa, x509, hashes, datetime, timedelta, timezone, NameOID
from task_04_certificate_status import check_certificate

# Generate a separate RSA key for the test certificates
test_private_key = rsa.generate_private_key(
    public_exponent=65537,
    key_size=2048
)

test_public_key = test_private_key.public_key()

test_subject = x509.Name([
    x509.NameAttribute(NameOID.COUNTRY_NAME, "PK"),
    x509.NameAttribute(NameOID.ORGANIZATION_NAME, "Lahore Garrison University"),
    x509.NameAttribute(NameOID.COMMON_NAME, "Test User")
])

now = datetime.now(timezone.utc)

# Create a valid test certificate
valid_cert = (
    x509.CertificateBuilder()
    .subject_name(test_subject)
    .issuer_name(test_subject)
    .public_key(test_public_key)
    .serial_number(x509.random_serial_number())
    .not_valid_before(now - timedelta(days=1))
    .not_valid_after(now + timedelta(days=30))
    .sign(test_private_key, hashes.SHA256())
)

# Create an expired test certificate
expired_cert = (
    x509.CertificateBuilder()
    .subject_name(test_subject)
    .issuer_name(test_subject)
    .public_key(test_public_key)
    .serial_number(x509.random_serial_number())
    .not_valid_before(now - timedelta(days=10))
    .not_valid_after(now - timedelta(days=1))
    .sign(test_private_key, hashes.SHA256())
)

# Create a CRL containing the valid certificate's serial number
revoked_entry = (
    x509.RevokedCertificateBuilder()
    .serial_number(valid_cert.serial_number)
    .revocation_date(now)
    .build()
)

test_crl = (
    x509.CertificateRevocationListBuilder()
    .issuer_name(test_subject)
    .last_update(now)
    .next_update(now + timedelta(days=30))
    .add_revoked_certificate(revoked_entry)
    .sign(test_private_key, hashes.SHA256())
)

# Display test results
print("VALID CERTIFICATE TEST:")
print(check_certificate(
    valid_cert,
    x509.CertificateRevocationListBuilder()
    .issuer_name(test_subject)
    .last_update(now)
    .next_update(now + timedelta(days=30))
    .sign(test_private_key, hashes.SHA256())
))

print("\nEXPIRED CERTIFICATE TEST:")
print(check_certificate(expired_cert, test_crl))

print("\nREVOKED CERTIFICATE TEST:")
print(check_certificate(valid_cert, test_crl))
