<div align="center">

# Information Security Labs

**A hands-on study of cryptographic algorithms, secure communication and digital trust.**

[![Python](https://img.shields.io/badge/Python-3.10%2B-3178C6?logo=python&logoColor=white)](https://www.python.org/)
![Laboratories](https://img.shields.io/badge/Laboratories-14-0F766E)
![Python scripts](https://img.shields.io/badge/Python%20scripts-49-0F766E)
[![Last commit](https://img.shields.io/github/last-commit/ZAINI-CODE/information-security-labs?color=0F766E)](https://github.com/ZAINI-CODE/information-security-labs/commits/main/)

[Explore the labs](#lab-index) · [Set up locally](#quick-start) · [View techniques](#technology-stack) · [Original reports](./Information%20Security_%20Lab.zip)

</div>

---

## About this repository

This collection documents practical Information Security coursework at Lahore Garrison University (BSCS, CC6306). It progresses from basic Python programming to classical and modern ciphers, cryptographic hashing, distributed trust, public-key cryptography, digital signatures, and certificate lifecycle management.

Each lab directory contains the extracted source scripts in `code/`. Every one of the 14 labs also has an `outputs/` directory with original screenshots where approved and privacy-safe transcribed results where images cannot be published. The original academic report archive is retained for reference.

| Learning track | What you will explore |
| :--- | :--- |
| **Programming foundations** | Control flow, collections, functions, modular arithmetic |
| **Confidentiality** | Classical ciphers, stream ciphers, AES-CBC and file encryption |
| **Integrity and authentication** | SHA-256, HMAC, PBKDF2, password verification, blockchain |
| **Digital trust** | Key exchange, RSA, ElGamal, ECC, ECDSA, X.509, CSR and CRL |

## Lab index

All 14 lab directories contain source files and output evidence. Use the links below to go directly to either folder.

| Lab | Practical focus | Python files | Source | Results |
| :---: | :--- | ---: | :---: | :---: |
| [01](./Lab-01) | Python basics — loops, conditionals, input and guessing game | 7 | [Code](./Lab-01/code) | [Outputs](./Lab-01/outputs) |
| [02](./Lab-02) | Data structures — lists, matrices, sets, tuples and dictionaries | 6 | [Code](./Lab-02/code) | [Outputs](./Lab-02/outputs) |
| [03](./Lab-03) | Affine, multiplicative and transposition ciphers; CrypTool exploration | 3 | [Code](./Lab-03/code) | [Outputs](./Lab-03/outputs) |
| [04](./Lab-04) | ARC4, Vernam, XSalsa20, custom stream cipher and key-reuse demonstration | 4 | [Code](./Lab-04/code) | [Outputs](./Lab-04/outputs) |
| [05](./Lab-05) | AES-CBC text and file encryption (Task 3, Parts 1–2) | 2 | [Code](./Lab-05/code) | [Outputs](./Lab-05/outputs) |
| [06](./Lab-06) | SHA-256 collisions, PBKDF2 stretching and salted password hashing | 4 | [Code](./Lab-06/code) | [Outputs](./Lab-06/outputs) |
| [07](./Lab-07) | Blockchain mining rewards and peer-to-peer synchronization | 2 | [Code](./Lab-07/code) | [Outputs](./Lab-07/outputs) |
| [08](./Lab-08) | Diffie–Hellman and a simulated man-in-the-middle exchange | 1 | [Code](./Lab-08/code) | [Outputs](./Lab-08/outputs) |
| [09](./Lab-09) | Chinese Remainder Theorem using a naive numerical search | 1 | [Code](./Lab-09/code) | [Outputs](./Lab-09/outputs) |
| [10](./Lab-10) | ElGamal encryption, ephemeral-key reuse and randomization | 3 | [Code](./Lab-10/code) | [Outputs](./Lab-10/outputs) |
| [11](./Lab-11) | RSA encryption, small-modulus audit and PKI fundamentals | 1 | [Code](./Lab-11/code) | [Outputs](./Lab-11/outputs) |
| [12](./Lab-12) | ECC point operations, ECDSA signing and signature verification | 6 | [Code](./Lab-12/code) | [Outputs](./Lab-12/outputs) |
| [13](./Lab-13) | Self-signed certificates, validation, revocation and tests | 5 | [Code](./Lab-13/code) | [Outputs](./Lab-13/outputs) |
| [14](./Lab-14) | CSR generation, X.509 certificates and CRL-based validation | 4 | [Code](./Lab-14/code) | [Outputs](./Lab-14/outputs) |

> The supplied Lab 05 report contains only Task 3's two AES programs; missing earlier code is not fabricated. Labs 08 and 11 retain their original multi-task programs. Lab 03 also includes a note for its non-Python CrypTool exercise.

## Output evidence

The extracted submission contains **52 task output records** across 14 labs. Original screenshots are included where safe; text files preserve observed results from withheld or unavailable images, without publishing private keys, passwords, phone numbers, or private notebook links. These records are from the supplied reports, not newly executed tests.

| Python fundamentals | Classical cryptography |
| :---: | :---: |
| [![Prime checking output](./Lab-01/outputs/task_03_prime_check.jpeg)](./Lab-01/outputs/task_03_prime_check.jpeg) | [![Affine cipher output](./Lab-03/outputs/task_01_affine_cipher.jpeg)](./Lab-03/outputs/task_01_affine_cipher.jpeg) |
| [Lab 01 results](./Lab-01/outputs) | [Lab 03 results](./Lab-03/outputs) |

## Selected experiments

<table>
<tr>
<td width="33%"><b>Data confidentiality</b><br><br><a href="./Lab-05/code/task_03_part_01_aes_cbc_text.py">AES-CBC text encryption</a><br>Encrypt, pad and restore a message with a 128-bit AES key.</td>
<td width="33%"><b>Number theory</b><br><br><a href="./Lab-09/code/task_01_chinese_remainder_theorem.py">Chinese Remainder Theorem</a><br>Find x = 23 for the congruences modulo 3, 5 and 7.</td>
<td width="33%"><b>Identity and trust</b><br><br><a href="./Lab-14/code/task_01_csr_certificate_generation.py">Certificate generation</a><br>Generate an RSA key pair, a CSR and a self-signed X.509 certificate.</td>
</tr>
</table>

## Quick start

### 1. Prerequisites

- Python 3.10 or newer (a modern Python version is recommended; compatibility with every dependency has not been tested).
- Git and pip.
- Windows, macOS or Linux.
- An editor or IDE such as VS Code, PyCharm or Google Colab.

### 2. Clone and prepare the environment

```bash
git clone https://github.com/ZAINI-CODE/information-security-labs.git
cd information-security-labs
python -m venv .venv
```

**Windows PowerShell**

```powershell
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux**

```bash
source .venv/bin/activate
```

### 3. Install the required libraries

Most exercises use Python's standard library. Install the third-party packages for AES, ECC and certificates:

```bash
python -m pip install pycryptodome ecdsa "cryptography>=42"
```

For the XSalsa20 exercise in Lab 04, install its separate package:

```bash
python -m pip install salsa20
```

The `salsa20` package may require native build tools depending on your operating system and Python version. CrypTool is a separate graphical application, not a pip dependency.

### 4. Run individual exercises

From the repository root:

```bash
python Lab-09/code/task_01_chinese_remainder_theorem.py
python Lab-12/code/task_01_point_addition.py
python Lab-14/code/task_01_csr_certificate_generation.py
```

For scripts that use other tasks in the same lab, keep the source files together. Interactive exercises ask for input in the terminal. The AES file exercise writes sample files in the current working directory; run it in a disposable directory.

## Technology stack

| Component | Role in the repository |
| :--- | :--- |
| Python | Main implementation language |
| `math`, `random`, `secrets` | Mathematical operations and random-number generation |
| `hashlib`, `hmac` | SHA-256, PBKDF2 and hash verification |
| `pycryptodome` | AES block cipher operations and padding |
| `salsa20` | XSalsa20 stream cipher |
| `ecdsa` | ECC digital signature generation and verification |
| `cryptography` | RSA keys, X.509 certificates, CSRs and CRLs |
| CrypTool | Graphical classical-cryptography exercises |
| Git and GitHub | Source organization, revision history and distribution |

## Repository layout

```text
information-security-labs/
├── Lab-01/
│   ├── code/
│   │   ├── task_01_even_odd.py
│   │   └── ...
│   └── outputs/                   # published evidence or safe output notes
├── Lab-02/ ... Lab-14/
│   ├── code/
│   └── outputs/
├── Information Security_ Lab.zip  # original report archive
└── README.md
```

### Validation and reproducibility

- The 49 extracted Python scripts passed static Python syntax checks.
- The source is transcribed from the provided lab reports, with minor formatting fixes and imports for tasks that depend on earlier exercises.
- Output images represent the original submitted exercises where safe to publish; output notes replace screenshots containing sensitive material.
- Random values, signatures, certificate serial numbers, timestamps and timings may differ when rerun.
- Syntax checks are not full runtime testing; install the dependencies and execute each exercise to reproduce its behavior.

## Responsible learning

These programs are **educational demonstrations**, not production-ready cryptography. Intentionally weak parameters and vulnerabilities are used in isolated examples to explain security principles. Use only test data and authorized systems. Never use real passwords or production private keys in these exercises or commit them to a public repository.

## Maintainer

**Muhammad Zain** · BS Computer Science · Lahore Garrison University

[GitHub profile](https://github.com/ZAINI-CODE) · [Repository issues](https://github.com/ZAINI-CODE/information-security-labs/issues) · [Commit history](https://github.com/ZAINI-CODE/information-security-labs/commits/main/)

No separate license has been declared in this repository.
