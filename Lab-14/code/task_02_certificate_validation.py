from task_01_csr_certificate_generation import certificate, serialization, x509, datetime, timezone

from cryptography.hazmat.primitives.asymmetric import padding

# Convert certificate into PEM format
certificate_pem = certificate.public_bytes(
    serialization.Encoding.PEM
)

# Load generated certificate
loaded_certificate = x509.load_pem_x509_certificate(
    certificate_pem
)

print("Certificate Loaded Successfully!")

# Verify certificate signature using its public key
try:
    loaded_certificate.public_key().verify(
        loaded_certificate.signature,
        loaded_certificate.tbs_certificate_bytes,
        padding.PKCS1v15(),
        loaded_certificate.signature_hash_algorithm
    )

    signature_valid = True
    print("Certificate Signature: VALID")

except Exception:
    signature_valid = False
    print("Certificate Signature: INVALID")

# Check certificate validity period
now = datetime.now(timezone.utc)

period_valid = (
    loaded_certificate.not_valid_before_utc
    <= now
    <= loaded_certificate.not_valid_after_utc
)

print("Certificate Validity Period:",
      "VALID" if period_valid else "EXPIRED")

# Final validation result
if signature_valid and period_valid:
    print("Certificate Validation: SUCCESSFUL")
else:
    print("Certificate Validation: FAILED")
