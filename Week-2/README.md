### Project : File Encryption Tool

This project is a Command Line Interface (CLI) File Encryption Tool built using Python.
It allows users to encrypt and decrypt files securely using a password, without storing any secret key on disk.

The encryption key is derived at runtime using PBKDF2 with SHA-256, and encryption is performed using Fernet (AES-based symmetric encryption).

# Objectives:
    It encrypts and decrypts the files using the same password.
    doesn't store secret key on device.

# Tech Stack
    Programming Language: Python
    Cryptography Library: cryptography
    Algorithm Used:
    1) PBKDF2 (SHA-256) for key derivation
    2) Fernet (AES + HMAC) for encryption

# How It Works
    User enters a file name.
    User selects Encrypt or Decrypt.
    User provides a password (hidden input).
    Password is converted into a secure encryption key using PBKDF2.
    File is encrypted or decrypted accordingly.

# Encryption file format
    16 bytes SALT
    salt is stored with the file(not secret)
    encryption is never stored

# Installation
# Install Required Library
pip install cryptography


# Usage
# Encrypt a File
python file_encryptor_password.py

Example:
Enter file name: sample.txt
Choose (E)ncrypt or (D)ecrypt: e
Enter password: ******

Output:
sample.txt.encrypted

# Decrypt a File
python file_encryptor_password.py

Example:

Enter file name: sample.txt.encrypted
Choose (E)ncrypt or (D)ecrypt: d
Enter password: ******

Output:
decrypted_sample.txt

# Note: This Project is for educational purposes only.
