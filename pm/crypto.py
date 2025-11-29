# Encryption / decryption function
import base64
import os
from typing import Tuple

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
from cryptography.fernet import Fernet

#parametr hay amn
DEFAULT_SALT_SIZE = 16
DEFAULT_ITERS = 390000

def new_salt(n: int = DEFAULT_SALT_SIZE) -> bytes:
    return os.urandom(n)

def derive_key(password: str , salt: bytes, iterations: int =DEFAULT_ITERS) -> bytes:
    pw = password.encode("utf-8")
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=32, salt=salt, iterations=iterations,)
    key = base64.urlsafe_b64encode(kdf.derive(pw))
    return key

def encrypt_bytes(key: bytes, data: bytes) -> bytes:
    f = Fernet(key)
    return f.encrypt(data)

def decrypt_bytes(key: bytes, token: bytes) -> bytes:
    f = Fernet(key)
    return f.decrypt(token)