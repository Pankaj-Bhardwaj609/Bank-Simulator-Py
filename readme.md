# Bank Simulator

An interactive Python + MySQL bank simulator where you can create customers, store them in a database, and perform ATM-style transactions like deposit, withdraw, and balance check.

## What You Can Do

Use this project from the terminal to:

- Add new bank customers
- Store customer details in MySQL
- Deposit money into an account
- Withdraw money from an account
- Check account balance
- Use a separate ATM menu for customer transactions

## Project Files

```text
Bank Simulator/
├── Bank_framework.py        # Bank account class and balance logic
├── customers.py   # Customer creation, MySQL connection, and admin menu
├── atm.py         # ATM menu for customer transactions
└── readme.md      # Project guide
```

## How The Files Work Together

`Bank_framework.py` contains the main `Bank` class. It handles account behavior like deposit, withdraw, balance update, and show balance.

`customers.py` connects to MySQL, creates the database/table, adds customers, searches customers by account number, and updates balances.

`atm.py` uses functions from `customers.py` and balance methods from `Bank_framework.py`. It lets a customer log in with an account number and use ATM options.

## Requirements

Make sure you have:

- Python installed
- MySQL Server running
- `mysql-connector-python` installed

Install the MySQL connector:

```powershell
pip install mysql-connector-python
```

## Database Setup

The project creates the database and table automatically.

Current database settings are inside `customers.py`:

```python
DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "726525",
    "database": "Bank",
}
```

Change the password if your MySQL password is different.

The `customers` table stores:

```text
id
name
acc_no
balance
phone
address
```

## Run Customer/Admin Menu

Use this command:

```powershell
python customers.py
```

You will see:

```text
1. Add customer
2. Deposit
3. Withdraw
4. Show balance
5. Exit
```

Example flow:

```text
Enter your choice: 1
How many customers do you want to add? 1

Customer 1
Enter customer name: Rahul
Enter account number: 1001
Enter opening balance: 5000
Enter phone number: 9876543210
Enter address: Delhi

1 customer(s) saved successfully.
```

## Run ATM

Use this command:

```powershell
python atm.py
```

The ATM asks for an account number:

```text
Enter account number: 1001

Welcome, Rahul
```

Then you can choose:

```text
ATM Menu
1. Deposit
2. Withdraw
3. Show balance
4. Exit
```

Example deposit:

```text
Enter your choice: 1
Enter deposit amount: 2000
Amount 2000.0 deposited successfully. Current balance: 7000.0
```

Example withdraw:

```text
Enter your choice: 2
Enter withdrawal amount: 1000
Amount 1000.0 withdrawn successfully. Current balance: 6000.0
```

Example balance check:

```text
Enter your choice: 3
Customer: Rahul
Account Number: 1001
Current Balance: 6000.0
```

## Main Program Logic

The transaction flow works like this:

```text
User enters account number
        |
customers.py searches customer in MySQL
        |
Bank_framework.py creates a Bank object
        |
Deposit / Withdraw / Show Balance runs
        |
customers.py updates new balance in MySQL
```

## Useful Notes

- Account numbers must be unique.
- Balance cannot be negative.
- Deposit and withdraw amounts must be greater than `0`.
- Withdrawal is blocked if the account does not have enough balance.
- MySQL errors are shown in the terminal if connection or database setup fails.

## Quick Test

1. Run `python customers.py`
2. Add one customer with account number `1001`
3. Run `python atm.py`
4. Enter account number `1001`
5. Deposit, withdraw, and check balance

If the final balance updates correctly, the project is working.
