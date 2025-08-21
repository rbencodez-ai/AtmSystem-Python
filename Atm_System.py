def main_menu():
    print("""Welcome to ATM
1. Check Balance
2. Deposit
3. Withdraw
4. Exit""")

class Account:
    def __init__(self, balance):
        self.__balance = int(balance)

    @property
    def balance(self):
        return self.__balance
    
    def deposit(self, amount):
        if amount <= 0:
            print("Invalid amount!")
        else:
            self.__balance += amount
            print(f"Amount {amount} added Successfully, Your Current Balance: {self.__balance}")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid amount!")
        elif amount > self.__balance:
            print("Insufficient Balance!")
        else:
            self.__balance -= amount
            print(f"Amount {amount} withdrawn Successfully, Your Current Balance: {self.__balance}")

account1 = Account(5000)

while True:
    main_menu()
    try:
        user_choice = int(input("Enter the numbers to perform the above calculations: ").strip())
    except ValueError:
        print("Only Integers are allowed!")
    else:
        if user_choice == 1:
            print(f"Your Current Balance: {account1.balance}")
        elif user_choice == 2:
            account1.deposit(int(input("Enter the amount you want to deposit: ")))
        elif user_choice == 3:
            account1.withdraw(int(input("Enter the amount you want to withdraw: ")))
        elif user_choice == 4:
            print("Thanks for using the Program!")
            print("Exiting......")
            break