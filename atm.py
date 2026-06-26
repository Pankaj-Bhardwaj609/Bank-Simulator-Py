from mysql.connector import Error

from Bank_framework import Bank
from customers import (
    create_connection,
    create_customer_table,
    create_database,
    get_amount,
    get_customer_by_account,
    update_customer_balance,
)


def login(connection):
    acc_no = input("Enter account number: ").strip()
    account = get_customer_by_account(connection, acc_no)

    if account is None:
        print("Account not found.")
        return None

    print(f"\nWelcome, {account.name}")
    return account


def show_atm_menu():
    print("\nATM Menu")
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Show balance")
    print("4. Exit")


def deposit(account, connection):
    amount = get_amount("Enter deposit amount: ")

    if account.update_balance(amount, "deposit"):
        update_customer_balance(connection, account)


def withdraw(account, connection):
    amount = get_amount("Enter withdrawal amount: ")

    if account.update_balance(amount, "withdraw"):
        update_customer_balance(connection, account)


def main():
    try:
        create_database()
        connection = create_connection()
        create_customer_table(connection)
        Bank.show_welcome("ATM")
        account = login(connection)

        if account is None:
            return

        while True:
            show_atm_menu()
            choice = input("Enter your choice: ").strip()

            if choice == "1":
                deposit(account, connection)
            elif choice == "2":
                withdraw(account, connection)
            elif choice == "3":
                account.show_balance()
            elif choice == "4":
                print("Thank you for using ATM.")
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
