# CLI Banking System

A **Command-Line Interface (CLI) Banking System** implemented in Python.  
This project allows users to **create accounts, login, deposit, withdraw, transfer funds, check balance, and view transaction history**.

---

## Folder Structure

CLI-Banking-System/
│
├── data/
│ ├── bank.txt # Master user data file
│ └── <username>.txt # Individual user transaction files
│
├── create_account.py # Script to create new user accounts
├── login_account.py # Script for login and banking operations
└── README.md


---

## Features

### Create Account
- Add first name, surname, age, mobile, Gmail, username, password
- Passwords are **securely stored**
- Initial deposit for accounts (Savings, Current, Salary)
- Validations for unique mobile, Gmail, username
- Minimum age restriction (18+)
- Stores user details in `bank.txt` and transaction file in `data/<username>.txt`

### Login & Banking Operations
- Login with **username and password**
- Deposit, Withdraw, Transfer funds
- Check balance
- View **full transaction history**
- View **mini statement** (last 5 transactions)
- Change password
- Safe input validations and error handling

### Security & Data
- All files stored in `data/` folder
- UTF-8 encoding for proper character handling

---

## Requirements

- Python 3.x
- No external libraries required (uses standard library: `os`, `datetime`, `hashlib`, `re`)

---

## Setup & Usage

1. **Clone repository**
```bash


