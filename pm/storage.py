# Storage handler (raed/write encrypted data)
import json
import os
from .crypto import encrypt_bytes, decrypt_bytes
from .database import load_db, save_db

DB_PATH = os.path.join(os.path.dirname(__file__), "data.json")
BASE_DIR = os.path.dirname(__file__)

def add_account(name , password, key):
    db = load_db(key)
    if db is None:
        print("Failed to decrypt database. Wrong master password or corrupted file")
        return
    if name in db:
        raise ValueError("Account already exists.")
    db[name] = password
    save_db(db, key)

def get_password(name, key):
    db = load_db(key)
    if db is None:
        print("Failed to decrypt database. Wrong master password or corrupted file")
        return None
    return db.get(name)

def update_password(name , new_password, key):
    db = load_db(key)
    if db is None:
        print("Failed to decrypt database. Wrong master password or corrupted file")
        return
    if name not in db:
        raise ValueError("Account not found.")
    db[name] = new_password
    save_db(db, key)

def delete_account(name, key):
    db = load_db(key)
    if db is None:
        print("Failed to decrypt database. Wrong master password or corrupted file")
        return
    if name not in db:
        raise ValueError("Account not found.")
    del db[name]
    save_db(db, key)

def list_account(key):
    db = load_db(key)
    if db is None:
        print("Failed to decrypt database. Wrong master password or corrupted file")
        return []
    return list(db.keys())    