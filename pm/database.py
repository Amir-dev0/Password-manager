import json
import os
from cryptography.fernet import Fernet

BASE_DIR = os.path.dirname(__file__)
DB_PATH = os.path.join(BASE_DIR, "password.db")

def load_db(key):
    f = Fernet(key)
    try:
        with open(DB_PATH, "rb") as file:
            encrypted = file.read()
            if not encrypted:
                return {}
            decrypted = f.decrypt(encrypted)
            return json.loads(decrypted.decode())
    except FileNotFoundError:
        return {}
    except Exception:
        return {}

def save_db(db, key):
    f = Fernet(key)
    encrypted = f.encrypt(json.dumps(db).encode())
    with open(DB_PATH, "wb") as file:
        file.write(encrypted)        