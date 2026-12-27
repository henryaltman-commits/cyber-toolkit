# Cyber-Toolkit CLI

A lightweight, zero-dependency Python command-line utility for auditing password entropy, generating cryptographic hashes, creating CSPRNG passwords, and demonstrating dictionary-based SHA-256 hash recovery.

## Features
- **Password Entropy Auditor:** Calculates bit strength ($L \times \log_2(N)$) and estimates brute-force GPU crack time.
- **Cryptographic Hash Generator:** Computes `MD5`, `SHA-256`, and `SHA-512` digests for UTF-8 strings.
- **Secure Password Generator:** Uses Python's `secrets` module (CSPRNG) to build high-entropy passwords.
- **Dictionary Attack Demo:** Demonstrates why unsalted fast hashes of common passwords are vulnerable to wordlist recovery.

## Quick Start
```bash
git clone https://github.com
cd cyber-toolkit
python3 toolkit.py


