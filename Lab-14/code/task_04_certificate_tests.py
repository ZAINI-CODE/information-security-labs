from task_03_crl_generation import certificate, crl, private_key, x509, hashes, datetime, timedelta, timezone
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives import serialization

def check_certificate(cert, revocation_list):
    now = datetime.now(timezone.utc)

    # Check certificate validity period
    if not (
        cert.not_valid_before_utc
        <= now
        <= cert.not_valid_after_utc
    ):
        return "INVALID: Certificate is expired or not yet valid."

    # Verify certificate signature
    try:
        cert.public_key().verify(
            cert.signature,
            cert.tbs_certificate_bytes,
            padding.PKCS1v15(),
            cert.signature_hash_algorithm
        )
    except Exception:
        return "INVALID: Certificate signature verification failed."

    # Check certificate revocation status
    revoked = revocation_list.get_revoked_certificate_by_serial_number(
        cert.serial_number
    )
    if revoked:
        return "REVOKED: Certificate is present in the CRL."

    return "VALID: Certificate is authentic and not revoked."

# Create an empty CRL for testing a valid certificate
empty_crl = (
    x509.CertificateRevocationListBuilder()
    .issuer_name(certificate.issuer)
    .last_update(datetime.now(timezone.utc))
    .next_update(datetime.now(timezone.utc) + timedelta(days=30))
    .sign(private_key, hashes.SHA256())
)

# Test 1: Valid certificate
print("TEST 1 - VALID CERTIFICATE:")
print(check_certificate(certificate, empty_crl))

# Test 2: Revoked certificate
print("\nTEST 2 - REVOKED CERTIFICATE:")
print(check_certificate(certificate, crl))

# Test 3: Invalid certificate (modified signature)
invalid_certificate = certificate.public_bytes(
    serialization.Encoding.DER
)
# Change the last byte to corrupt the certificate
invalid_certificate = (
    invalid_certificate[:-1]
    + bytes([invalid_certificate[-1] ^ 1])
)
try:
    invalid_certificate = x509.load_der_x509_certificate(
        invalid_certificate
    )
    print("\nTEST 3 - INVALID CERTIFICATE:")
    print(check_certificate(invalid_certificate, empty_crl))
except Exception:
    print("\nTEST 3 - INVALID CERTIFICATE:")
    print("INVALID: Certificate data is corrupted.")
