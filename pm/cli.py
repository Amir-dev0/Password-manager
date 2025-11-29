# CLI entry point
import argparse

from .storage import add_account, get_password, update_password, delete_account, list_account
from .master import get_master_key



def main():
    parser = argparse.ArgumentParser(description="Password Manager CLI")
    subparsers = parser.add_subparsers(dest="command")

    add_parser = subparsers.add_parser("add" , help="Add a new account")
    add_parser.add_argument("name")
    add_parser.add_argument("password")


    get_parser = subparsers.add_parser("get" , help="Get account password")
    get_parser.add_argument("name")


    update_parser = subparsers.add_parser("update" , help="Update your password")
    update_parser.add_argument("name")
    update_parser.add_argument("new_password")


    delete_parser = subparsers.add_parser("delete" , help="Delete an account")
    delete_parser.add_argument("name")

    list_parser = subparsers.add_parser("list", help="List all accounts")

    change_parser = subparsers.add_parser("change-master", help="change master password")

    args = parser.parse_args()

    MASTER_KEY = get_master_key()
    
    if args.command == "add":
        add_account(args.name , args.password, MASTER_KEY)
        print(f"Account '{args.name}' added.")

    elif args.command == "get":
        pwd = get_password(args.name, MASTER_KEY)
        if pwd is None:
            print("Account not found.")
        else:
            print(f"Password: {pwd}")

    elif args.command == "update":
        try:
            update_password(args.name , args.new_password,MASTER_KEY)
            print("Password updated.")

        except ValueError as e:
            print(e)

    elif args.command == "delete":
        try:
            delete_account(args.name, MASTER_KEY)
            print("Account deleted.")

        except ValueError as e:
            print(e)

    elif args.command == "list":
        accounts = list_account(MASTER_KEY)
        if not accounts:
            print("No accounts stored.")
        else:
            print("Accounts:")
            for acc in accounts:
                print(" -", acc)         


    elif args.command == "change-master":
        from .master import change_master_password
        change_master_password()
                       

    else:
        parser.print_help()    


                            

