from task_03_certificate_revocation import certificate, crl, datetime, timezone
from cryptography.hazmat.primitives.asymmetric import padding

def check_certificate(cert, revocation_list):
    now = datetime.now(timezone.utc)

    # Check certificate validity period
    if not (cert.not_valid_before_utc <= now <=
            cert.not_valid_after_utc):
        return "INVALID: Certificate is expired or not yet valid."

    # Check certificate signature
    try:
        cert.public_key().verify(
            cert.signature,
            cert.tbs_certificate_bytes,
            padding.PKCS1v15(),
            cert.signature_hash_algorithm
        )
    except Exception:
        return "INVALID: Certificate signature verification failed."

    # Check revocation status
    for revoked in revocation_list:
        if revoked.serial_number == cert.serial_number:
            return "REVOKED: Certificate has been revoked."

    return "VALID: Certificate is authentic and not revoked."

# Check generated certificate
print("Certificate Status:", check_certificate(certificate, crl))
