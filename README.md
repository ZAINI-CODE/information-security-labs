# Information Security Labs

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Security](https://img.shields.io/badge/Information-Security-0969DA)
![Labs](https://img.shields.io/badge/Labs-14-238636)

Practical BSCS Information Security laboratory exercises covering cryptography, hashing, blockchain, digital signatures and public-key infrastructure.

## Lab collection

The original reports are available in the [lab archive](./Information%20Security_%20Lab.zip). The repository is being organized into 14 individual lab directories, with separate Python source and output files for each practical task. Source extraction is in progress; directory presence alone does not indicate a completed lab.

| Lab | Topic |
| --- | --- |
| 01–04 | Foundational security exercises (see original reports) |
| 05 | AES block ciphers and file encryption |
| 06 | SHA-256, birthday collisions and password hashing |
| 07 | Blockchain mining rewards and peer synchronization |
| 08 | Diffie–Hellman key exchange |
| 09 | Chinese Remainder Theorem |
| 10 | ElGamal cryptosystem |
| 11 | RSA and public-key authenticity |
| 12 | Elliptic curve cryptography and ECDSA |
| 13 | Digital certificates and revocation |
| 14 | Public-key infrastructure, CSR and CRL |

## Technology stack

| Technology | Purpose |
| --- | --- |
| Python 3.10+ | Lab implementation |
| hashlib, hmac | Hashing and authentication |
| secrets | Secure random number generation |
| PyCryptodome | AES encryption |
| ecdsa | Elliptic curve signatures |
| cryptography | RSA keys, X.509 certificates and CRLs |
| Git / GitHub | Version control |
| VS Code / Google Colab | Optional execution environments |

## Requirements and setup

Install Python 3.10 or newer, pip and optionally Git. Windows, Linux and macOS are supported by the recommended Python environment.

```bash
git clone https://github.com/ZAINI-CODE/information-security-labs.git
cd information-security-labs
python -m venv .venv
```

Activate the environment on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

On Linux or macOS:

```bash
source .venv/bin/activate
```

Install the external packages used in the reviewed lab reports:

```bash
python -m pip install pycryptodome ecdsa "cryptography>=42"
```

Standard-library modules do not require installation. Additional dependencies may be needed for individual exercises.

## Repository structure

Target organization:

```text
information-security-labs/
├── Lab-01/
├── Lab-02/
├── ...
├── Lab-14/
│   ├── task_01.py
│   ├── output_01.txt
│   ├── task_02.py
│   └── output_02.txt
├── Information Security_ Lab.zip
└── README.md
```

Each lab will contain its original task code and corresponding output separately. Original screenshot outputs may be stored as PNG files instead of text. The tree illustrates the intended naming convention, not a verified inventory.

## Running exercises

After the relevant source file has been added, open its lab directory and run the actual Python filename:

```bash
python task_01.py
```

Some exercises depend on earlier tasks. Random keys, signatures, timestamps and execution times may differ between runs.

## Version control

Each task should receive a focused commit with a descriptive 4–8 word message. Keep code and its corresponding output together where possible. Do not commit credentials, production private keys, virtual environments or caches.

## Responsible use

These exercises are for authorized academic environments only. Toy cryptographic parameters and intentionally insecure examples are not suitable for production.

## Maintainer

[ZAINI-CODE](https://github.com/ZAINI-CODE) · [Report an issue](https://github.com/ZAINI-CODE/information-security-labs/issues)

No standalone license has been specified.
