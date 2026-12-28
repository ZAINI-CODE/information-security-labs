from task_01_csr_certificate_generation import certificate, private_key, x509, hashes, datetime, timedelta, timezone

# Create a revoked certificate entry
revoked_certificate = (
    x509.RevokedCertificateBuilder()
    .serial_number(certificate.serial_number)
    .revocation_date(datetime.now(timezone.utc))
    .build()
)

# Generate Certificate Revocation List (CRL)
crl = (
    x509.CertificateRevocationListBuilder()
    .issuer_name(certificate.issuer)
    .last_update(datetime.now(timezone.utc))
    .next_update(datetime.now(timezone.utc) + timedelta(days=30))
    .add_revoked_certificate(revoked_certificate)
    .sign(private_key, hashes.SHA256())
)

print("Certificate Revocation List (CRL) Created Successfully!")
print("Revoked Certificate Serial Number:",
      revoked_certificate.serial_number)

print("Total Revoked Certificates:", len(crl))

# Check whether certificate is present in CRL
revoked = crl.get_revoked_certificate_by_serial_number(
    certificate.serial_number
)

if revoked:
    print("Certificate Status: REVOKED")
else:
    print("Certificate Status: NOT REVOKED")
