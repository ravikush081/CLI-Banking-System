# create_account.py
import re
import os
import hashlib

DATA_DIR = "data"
MASTER_FILE = os.path.join(DATA_DIR, "bank.txt")
ENC = "utf-8"

# Ensure data folder exists
if not os.path.exists(DATA_DIR):
    os.makedirs(DATA_DIR)

if not os.path.exists(MASTER_FILE):
    open(MASTER_FILE, "w", encoding=ENC).close()


# ----------------- Helper Functions -----------------
def hash_password(password):
    return hashlib.sha256(password.encode(ENC)).hexdigest()


def validate_name(value):
    if not value.isalpha():
        print("Please enter a valid name!")
        return None
    elif not value[0].isupper():
        print("First letter must be capital!")
        return None
    return value


def get_input(prompt):
    while True:
        result = validate_name(input(prompt))
        if result:
            return result


def valid_age():
    while True:
        age = input("Enter your age: ")
        if not age.isdigit() or int(age) < 18:
            print("Age must be numeric and at least 18!")
        else:
            return age


def valid_mobile():
    while True:
        mobile = input("Enter Mobile (10 digits): ")
        if not mobile.isdigit() or len(mobile) != 10 or mobile[0] == "0":
            print("Invalid mobile number!")
            continue
        # Check duplicates
        with open(MASTER_FILE, "r", encoding=ENC) as f:
            for line in f:
                if len(line.strip()) == 0:
                    continue
                if mobile in line:
                    print("Mobile already exists!")
                    break
            else:
                return "+91" + mobile


def valid_gmail():
    while True:
        gmail = input("Enter Gmail: ").strip().lower()
        if not gmail.endswith("@gmail.com") or " " in gmail:
            print("Invalid Gmail!")
            continue
        with open(MASTER_FILE, "r", encoding=ENC) as f:
            for line in f:
                if gmail in line.lower():
                    print("Gmail already exists!")
                    break
            else:
                return gmail


def valid_username():
    while True:
        username = input("Enter username (min 8 chars, letters+digits): ")
        if not re.match(r"^[A-Za-z0-9]{8,}$", username):
            print("Invalid username format!")
            continue
        with open(MASTER_FILE, "r", encoding=ENC) as f:
            for line in f:
                if username in line:
                    print("Username already exists!")
                    break
            else:
                return username


def valid_password():
    while True:
        password = input("Enter password (min 8 chars, upper, lower, digit, special): ")
        if len(password) < 8 \
           or not re.search("[A-Z]", password) \
           or not re.search("[a-z]", password) \
           or not re.search("[0-9]", password) \
           or not re.search("[@#$%^&+=!]", password):
            print("Password does not meet criteria!")
        else:
            return hash_password(password)


def account_type():
    types = ["Savings", "Current", "Salary"]
    while True:
        print("Account Type Options:")
        for i, t in enumerate(types, 1):
            print(f"{i}. {t}")
        choice = input("Choose 1-3: ")
        if choice in ["1", "2", "3"]:
            return types[int(choice)-1]
        print("Invalid choice!")


# ----------------- Main Function -----------------
def main():
    print("=== Create New Account ===")
    firstname = get_input("Enter First Name: ")
    surname = get_input("Enter Surname: ")
    age = valid_age()
    mobile = valid_mobile()
    gmail = valid_gmail()
    username = valid_username()
    password = valid_password()
    acc_type = account_type()

    # Initial deposit
    while True:
        try:
            deposit = int(input(f"Enter initial deposit for {acc_type} account: "))
            min_dep = {"Savings": 500, "Current": 5000, "Salary": 1000}
            if deposit < min_dep[acc_type]:
                print(f"Minimum deposit for {acc_type} account is {min_dep[acc_type]}")
                continue
            break
        except ValueError:
            print("Enter digits only!")

    # Save to master file
    with open(MASTER_FILE, "a", encoding=ENC) as f:
        f.write(f"{firstname},{surname},{age},{mobile},{gmail},{username},{password},{acc_type},{deposit}\n")

    # Create user transaction file
    user_file = os.path.join(DATA_DIR, f"{username}.txt")
    with open(user_file, "w", encoding=ENC) as f:
        f.write(f"{deposit}, initial deposit\n")

    print(f"\nAccount created successfully! Username: {username}")


if __name__ == "__main__":
    main()
