# Multi-Account Banking Application

class BankAccount:

    # Class variables
    total_accounts = 0
    interest_rate = 5.0

    # Constructor
    def __init__(self, account_number, name, balance):

        self._account_number = account_number
        self.name = name
        self.__balance = balance
        self.transaction_history = []

        BankAccount.total_accounts += 1

        self.transaction_history.append(
            "Account created with balance Rs. " + str(balance)
        )

    # Static method to validate account number
    @staticmethod
    def validate_account_number(account_number):

        return account_number.isdigit() and len(account_number) == 10

    # Deposit money
    def deposit(self, amount):

        if amount > 0:
            self.__balance += amount

            self.transaction_history.append(
                "Deposited Rs. " + str(amount)
            )

            print("Amount deposited successfully!")

        else:
            print("Invalid deposit amount!")

    # Withdraw money with overdraft protection
    def withdraw(self, amount):

        if amount <= 0:
            print("Invalid withdrawal amount!")

        elif amount > self.__balance:
            print("Insufficient balance! Overdraft not allowed.")

        else:
            self.__balance -= amount

            self.transaction_history.append(
                "Withdrawn Rs. " + str(amount)
            )

            print("Withdrawal successful!")

    # Transfer money between two accounts
    def transfer(self, receiver, amount):

        if amount <= 0:
            print("Invalid transfer amount!")

        elif amount > self.__balance:
            print("Insufficient balance! Transfer failed.")

        else:
            self.__balance -= amount
            receiver.__balance += amount

            self.transaction_history.append(
                "Transferred Rs. " + str(amount) +
                " to " + receiver._account_number
            )

            receiver.transaction_history.append(
                "Received Rs. " + str(amount) +
                " from " + self._account_number
            )

            print("Transfer successful!")

    # Check balance
    def check_balance(self):

        print("Account Holder:", self.name)
        print("Account Number:", self._account_number)
        print("Available Balance: Rs.", self.__balance)

    # View transaction history
    def show_history(self):

        print("\n===== TRANSACTION HISTORY =====")

        for transaction in self.transaction_history:
            print(transaction)

    # Apply bank interest
    def apply_interest(self):

        interest = self.__balance * BankAccount.interest_rate / 100

        self.__balance += interest

        self.transaction_history.append(
            "Interest credited Rs. " + str(round(interest, 2))
        )

        print("Interest credited: Rs.", round(interest, 2))

    # Class method to update interest rate
    @classmethod
    def update_interest_rate(cls, new_rate):

        if new_rate >= 0:
            cls.interest_rate = new_rate
            print("Interest rate updated successfully!")

        else:
            print("Invalid interest rate!")

    # Display total accounts
    @classmethod
    def display_total_accounts(cls):

        print("Total Bank Accounts:", cls.total_accounts)


# Dictionary to store multiple accounts
accounts = {}


# Main menu
while True:

    print("\n===== BANKING APPLICATION =====")
    print("1. Create Account")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Transfer Money")
    print("5. Check Balance")
    print("6. View Transaction History")
    print("7. Update Interest Rate")
    print("8. Apply Interest")
    print("9. Display Total Accounts")
    print("10. Exit")

    try:
        choice = int(input("Enter your choice: "))

    except ValueError:
        print("Please enter a valid menu number!")
        continue

    # 1. Create Account
    if choice == 1:

        account_number = input("Enter 10-digit account number: ")

        if not BankAccount.validate_account_number(account_number):
            print("Invalid account number!")
            continue

        if account_number in accounts:
            print("Account already exists!")
            continue

        name = input("Enter account holder name: ")

        try:
            balance = float(input("Enter initial balance: "))

            if balance < 0:
                print("Initial balance cannot be negative!")
                continue

        except ValueError:
            print("Enter a valid balance!")
            continue

        accounts[account_number] = BankAccount(
            account_number, name, balance
        )

        print("Account created successfully!")

    # 2. Deposit
    elif choice == 2:

        account_number = input("Enter account number: ")

        if account_number in accounts:

            try:
                amount = float(input("Enter deposit amount: "))
                accounts[account_number].deposit(amount)

            except ValueError:
                print("Enter a valid amount!")

        else:
            print("Account not found!")

    # 3. Withdraw
    elif choice == 3:

        account_number = input("Enter account number: ")

        if account_number in accounts:

            try:
                amount = float(input("Enter withdrawal amount: "))
                accounts[account_number].withdraw(amount)

            except ValueError:
                print("Enter a valid amount!")

        else:
            print("Account not found!")

    # 4. Transfer
    elif choice == 4:

        sender_number = input("Enter sender account number: ")
        receiver_number = input("Enter receiver account number: ")

        if sender_number in accounts and receiver_number in accounts:

            if sender_number == receiver_number:
                print("Cannot transfer to the same account!")

            else:
                try:
                    amount = float(input("Enter transfer amount: "))

                    accounts[sender_number].transfer(
                        accounts[receiver_number], amount
                    )

                except ValueError:
                    print("Enter a valid amount!")

        else:
            print("One or both accounts not found!")

    # 5. Check Balance
    elif choice == 5:

        account_number = input("Enter account number: ")

        if account_number in accounts:
            accounts[account_number].check_balance()

        else:
            print("Account not found!")

    # 6. Transaction History
    elif choice == 6:

        account_number = input("Enter account number: ")

        if account_number in accounts:
            accounts[account_number].show_history()

        else:
            print("Account not found!")

    # 7. Update Interest Rate
    elif choice == 7:

        try:
            rate = float(input("Enter new interest rate: "))
            BankAccount.update_interest_rate(rate)

        except ValueError:
            print("Enter a valid interest rate!")

    # 8. Apply Interest
    elif choice == 8:

        account_number = input("Enter account number: ")

        if account_number in accounts:
            accounts[account_number].apply_interest()

        else:
            print("Account not found!")

    # 9. Total Accounts
    elif choice == 9:

        BankAccount.display_total_accounts()

    # 10. Exit
    elif choice == 10:

        print("Thank you for using our banking application!")
        break

    else:
        print("Invalid choice! Try again.")
