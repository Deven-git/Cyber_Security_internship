from cryptography.fernet import Fernet, InvalidToken
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.backends import default_backend
import base64
import os
from getpass import getpass

def derive_key(password: str, salt: bytes):
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=100000,
        backend=default_backend()
    )
    return base64.urlsafe_b64encode(kdf.derive(password.encode()))

def encrypt_file(filename):
    password = getpass("Enter password: ")

    salt = os.urandom(16)
    key = derive_key(password, salt)
    cipher = Fernet(key)

    with open(filename, "rb") as f:
        data = f.read()

    encrypted_data = cipher.encrypt(data)

    with open(filename + ".encrypted", "wb") as f:
        f.write(salt + encrypted_data)

    print("File Encrypted Successfully!")

def decrypt_file(filename):
    password = getpass("Enter password: ")

    with open(filename, "rb") as f:
        salt = f.read(16)
        encrypted_data = f.read()

    key = derive_key(password, salt)
    cipher = Fernet(key)

    try:
        decrypted_data = cipher.decrypt(encrypted_data)
    except InvalidToken:
        print("Wrong password or corrupted file!")
        return

    output_file = filename.replace(".encrypted", "")
    with open("decrypted_" + output_file, "wb") as f:
        f.write(decrypted_data)

    print("File Decrypted Successfully!")

FILE = input("Enter file name: ")
choice = input("Choose (E)ncrypt or (D)ecrypt: ").lower()

if choice == "e":
    encrypt_file(FILE)
elif choice == "d":
    decrypt_file(FILE)
else:
    print("Invalid choice")
