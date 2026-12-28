from task_01_certificate_generation import certificate, serialization

from cryptography import x509
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding
from datetime import datetime, timezone

# Convert certificate to PEM format
certificate_pem = certificate.public_bytes(
    serialization.Encoding.PEM
)

# Load certificate
loaded_certificate = x509.load_pem_x509_certificate(
    certificate_pem
)

# Verify self-signed certificate signature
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

if (loaded_certificate.not_valid_before_utc <= now <=
        loaded_certificate.not_valid_after_utc):
    period_valid = True
    print("Certificate Validity Period: VALID")
else:
    period_valid = False
    print("Certificate Validity Period: EXPIRED or NOT YET VALID")

print("Certificate Validation:",
      "SUCCESSFUL" if signature_valid and period_valid else
"FAILED")
