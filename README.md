# Information Security Labs

![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![Domain](https://img.shields.io/badge/Domain-Information%20Security-0969DA)
![Purpose](https://img.shields.io/badge/Purpose-Educational-238636)

A collection of academic information security lab materials for exploring cryptography, data integrity, authentication, and secure communication through practical exercises.

## Table of contents

- [Overview](#overview)
- [Learning objectives](#learning-objectives)
- [Technology stack](#technology-stack)
- [Requirements](#requirements)
- [Getting started](#getting-started)
- [Repository structure](#repository-structure)
- [Running the labs](#running-the-labs)
- [Version control](#version-control)
- [Security and responsible use](#security-and-responsible-use)

## Overview

This repository distributes information security laboratory materials in a downloadable ZIP archive. It is intended for computer science students and learners interested in practical security fundamentals.

## Learning objectives

The following are relevant study areas for information security labs; consult the extracted materials for the exact exercises included.

| Area | Concepts |
| --- | --- |
| Cryptography | Symmetric and asymmetric encryption, modular arithmetic |
| Key exchange | Diffie–Hellman and secure communication |
| Hashing | SHA-256, HMAC, salting and password stretching |
| Public-key cryptography | RSA, ElGamal and elliptic curve cryptography |
| Authentication | Digital signatures and certificate validation |
| PKI | X.509 certificates, CSRs and revocation |
| Integrity | Hash verification and blockchain fundamentals |

## Technology stack

The following is a recommended environment for Python-based security exercises, rather than a verified inventory of the archive.

| Technology | Purpose |
| --- | --- |
| Python 3 | Implementing and executing lab exercises |
| hashlib | Hashing and PBKDF2 |
| hmac | Message authentication |
| secrets | Cryptographically secure random values |
| cryptography | Public-key algorithms, signatures and certificates |
| pip / venv | Dependency and environment management |
| Git / GitHub | Source distribution and version control |
| VS Code or Jupyter | Optional development environment |

## Requirements

- Python 3.10 or newer recommended (check individual exercise compatibility).
- pip and Python virtual environment support.
- Windows, macOS or Linux.
- Git, if cloning rather than downloading.
- A ZIP extraction utility and a text editor or IDE.
- Internet access for initial dependency installation.

## Getting started

### 1. Clone or download

```bash
git clone https://github.com/ZAINI-CODE/information-security-labs.git
cd information-security-labs
```

Alternatively, [download the lab archive](./Information%20Security_%20Lab.zip) directly from GitHub.

### 2. Extract the lab materials

Windows PowerShell:

```powershell
Expand-Archive -LiteralPath "Information Security_ Lab.zip" -DestinationPath "labs"
```

macOS / Linux:

```bash
unzip "Information Security_ Lab.zip" -d labs
```

### 3. Create an isolated Python environment

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

macOS / Linux:

```bash
source .venv/bin/activate
```

### 4. Install dependencies

If the extracted materials contain a requirements.txt file, navigate to its directory and run:

```bash
python -m pip install -r requirements.txt
```

For exercises importing the cryptography package, if no dependency manifest is provided:

```bash
python -m pip install cryptography
```

Standard-library modules such as hashlib, hmac and secrets do not require separate installation. Install other packages only as required by individual exercises.

## Repository structure

```text
information-security-labs/
├── Information Security_ Lab.zip
└── README.md
```

The lab materials are packaged in the ZIP archive rather than exposed as individual source files at the repository root.

## Running the labs

1. Open the extracted labs directory in your editor.
2. Select an exercise and read its instructions.
3. Activate the virtual environment and install any required dependencies.
4. Run the selected Python script using the actual filename:

   ```bash
   python path/to/exercise.py
   ```

5. Review the output and compare it with the exercise requirements.

The command above is a template; replace the path with the actual extracted script path.

## Troubleshooting

| Issue | Suggested resolution |
| --- | --- |
| Python not found | Install Python and check that it is on PATH; on Windows try the py launcher. |
| ModuleNotFoundError | Activate the environment and install the dependency required by the script. |
| File not found | Extract the archive and check the script path. |
| PowerShell activation blocked | Use the virtual environment interpreter directly, e.g. .venv\Scripts\python.exe. |

## Version control

Use focused commits for individual changes, with concise descriptive messages. Avoid committing virtual environments, caches, private keys, credentials or generated sensitive files.

## Security and responsible use

These materials are intended for education and authorized laboratory environments. Use only test data and systems you own or have permission to assess. Educational cryptographic implementations and deliberately weakened parameters must not be used to protect production data.

## License

No standalone license file is currently present at the repository root. Do not assume that public availability grants unrestricted redistribution rights.

## Maintainer

[ZAINI-CODE](https://github.com/ZAINI-CODE)

For questions or corrections, use the repository's [Issues](https://github.com/ZAINI-CODE/information-security-labs/issues) page.
