import os 
import json
from getpass import getpass
from .crypto import derive_key, new_salt
from .database import load_db, save_db

BASE_DIR = os.path.dirname(__file__)
MASTER_INFO_PATH = os.path.join(BASE_DIR, "master.key")

def get_master_key():
    if not os.path.exists(MASTER_INFO_PATH):
        print("No master password found.")
        print("let's create one.")

        while True:
            p1 = getpass("Create master password: ")
            p2 = getpass("Confirm master password: ")
            if p1 == p2:
                break
            print("Password do not match. Try again.")
        salt = new_salt()
        key = derive_key(p1, salt)

        data = {
            "salt": salt.hex()
        }
        with open(MASTER_INFO_PATH, "w") as f:
            json.dump(data, f, indent=4)
            return key    

    with open(MASTER_INFO_PATH, "r") as f:
        data = json.load(f)

    salt = bytes.fromhex(data["salt"])   


    pw = getpass("Enter your master password: ")

    key = derive_key(pw, salt)
    return key

def change_master_password():
    print("Changing master password...")

    old_key = get_master_key()
    
    db = load_db(old_key)

    while True:
        p1 = getpass("New master password: ")
        p2 = getpass("Confirm new master password: ")
        if p1 == p2:
            break
        print("Password do not match. Try again.")

    new_salt = os.urandom(16)
    new_key = derive_key(p1, new_salt)

    save_db(db, new_key)

    data = {"salt": new_salt.hex()}
    with open(MASTER_INFO_PATH, "w") as f:
        json.dump(data, f, indent=4)

    print("Master password successfully changed.")   
    return True