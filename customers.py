import mysql.connector
from mysql.connector import Error

from Bank_framework import Bank


DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "726525", # Update with your MySQL password
    "database": "Bank", # Update with your database name
}


def create_database():
    connection = mysql.connector.connect(
        host=DB_CONFIG["host"],
        user=DB_CONFIG["user"],
        password=DB_CONFIG["password"],
    )
    cursor = connection.cursor()
    cursor.execute(f"CREATE DATABASE IF NOT EXISTS {DB_CONFIG['database']}")
    cursor.close()
    connection.close()


def create_connection():
    return mysql.connector.connect(**DB_CONFIG)


def create_customer_table(connection):
    query = """
    CREATE TABLE IF NOT EXISTS customers (
        id INT AUTO_INCREMENT PRIMARY KEY,
        name VARCHAR(100) NOT NULL,
        acc_no VARCHAR(30) NOT NULL UNIQUE,
        balance DECIMAL(12, 2) NOT NULL DEFAULT 0.00,
        phone VARCHAR(15),
        address VARCHAR(255)
    )
    """
    cursor = connection.cursor()
    cursor.execute(query)
    connection.commit()
    cursor.close()


def get_positive_int(message):
    while True:
        try:
            value = int(input(message))
            if value > 0:
                return value
            print("Please enter a number greater than 0.")
        except ValueError:
            print("Please enter a valid number.")


def get_balance(message):
    while True:
        try:
            value = float(input(message))
            if value >= 0:
                return value
            print("Balance cannot be negative.")
        except ValueError:
            print("Please enter a valid balance.")


def get_amount(message):
    while True:
        try:
            value = float(input(message))
            if value > 0:
                return value
            print("Amount must be greater than 0.")
        except ValueError:
            print("Please enter a valid amount.")


def get_customer_input():
    name = input("Enter customer name: ").strip()
    while not name:
        print("Name cannot be empty.")
        name = input("Enter customer name: ").strip()

    acc_no = input("Enter account number: ").strip()
    while not acc_no:
        print("Account number cannot be empty.")
        acc_no = input("Enter account number: ").strip()

    balance = get_balance("Enter opening balance: ")
    phone = input("Enter phone number: ").strip()
    address = input("Enter address: ").strip()

    return {
        "name": name,
        "acc_no": acc_no,
        "balance": balance,
        "phone": phone,
        "address": address,
    }


def insert_customers(connection, customers):
    query = """
    INSERT INTO customers (name, acc_no, balance, phone, address)
    VALUES (%s, %s, %s, %s, %s)
    """
    values = [
        (
            customer["name"],
            customer["acc_no"],
            customer["balance"],
            customer["phone"],
            customer["address"],
        )
        for customer in customers
    ]

    cursor = connection.cursor()
    cursor.executemany(query, values)
    connection.commit()
    cursor.close()


def get_customer_by_account(connection, acc_no):
    query = """
    SELECT name, acc_no, balance
    FROM customers
    WHERE acc_no = %s
    """
    cursor = connection.cursor(dictionary=True)
    cursor.execute(query, (acc_no,))
    customer = cursor.fetchone()
    cursor.close()

    if customer is None:
        return None

    return Bank(customer["name"], customer["acc_no"], customer["balance"])


def update_customer_balance(connection, account):
    query = """
    UPDATE customers
    SET balance = %s
    WHERE acc_no = %s
    """
    cursor = connection.cursor()
    cursor.execute(query, (account.balance, account.acc_no))
    connection.commit()
    cursor.close()


def add_customers(connection):
    customers = []
    total_customers = get_positive_int("How many customers do you want to add? ")

    for index in range(total_customers):
        print(f"\nCustomer {index + 1}")
        customers.append(get_customer_input())

    insert_customers(connection, customers)
    print(f"\n{len(customers)} customer(s) saved successfully.")


def find_account(connection):
    acc_no = input("Enter account number: ").strip()
    account = get_customer_by_account(connection, acc_no)

    if account is None:
        print("Customer not found.")

    return account


def deposit_to_customer(connection):
    account = find_account(connection)
    if account is None:
        return

    amount = get_amount("Enter deposit amount: ")
    if account.deposit(amount):
        update_customer_balance(connection, account)


def withdraw_from_customer(connection):
    account = find_account(connection)
    if account is None:
        return

    amount = get_amount("Enter withdrawal amount: ")
    if account.withdraw(amount):
        update_customer_balance(connection, account)


def show_customer_balance(connection):
    account = find_account(connection)
    if account is not None:
        account.show_balance()


def show_menu():
    print("\n1. Add customer")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Show balance")
    print("5. Exit")


def main():
    try:
        create_database()
        connection = create_connection()
        create_customer_table(connection)
        Bank.show_welcome("Simulator")

        while True:
            show_menu()
            choice = input("Enter your choice: ").strip()

            if choice == "1":
                add_customers(connection)
            elif choice == "2":
                deposit_to_customer(connection)
            elif choice == "3":
                withdraw_from_customer(connection)
            elif choice == "4":
                show_customer_balance(connection)
            elif choice == "5":
                print("Thank you for using State Bank of India Simulator.")
                break
            else:
                print("Invalid choice. Please try again.")
    except Error as error:
        print(f"MySQL error: {error}")
    finally:
        if "connection" in locals() and connection.is_connected():
            connection.close()


if __name__ == "__main__":
    main()
