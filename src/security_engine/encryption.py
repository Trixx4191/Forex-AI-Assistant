from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.backends import default_backend
from cryptography.fernet import Fernet
import base64
import os

def generate_key(password: str, salt: bytes):
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=390000,
        backend=default_backend()
    )
    return base64.urlsafe_b64encode(kdf.derive(password.encode()))

def encrypt_file(file_path, password):
    salt = os.urandom(16)
    key = generate_key(password, salt)
    f = Fernet(key)

    with open(file_path, 'rb') as file:
        data = file.read()

    encrypted = f.encrypt(data)

    with open(file_path + ".enc", 'wb') as file:
        file.write(salt + encrypted)

    print(f"Encrypted: {file_path}")

def decrypt_file(file_path, password):
    with open(file_path, 'rb') as file:
        salt = file.read(16)
        encrypted_data = file.read()

    key = generate_key(password, salt)
    f = Fernet(key)
    decrypted = f.decrypt(encrypted_data)

    with open(file_path.replace(".enc", ".dec"), 'wb') as file:
        file.write(decrypted)

    print("File decrypted")
