#Exercise 5

class BankAccount:
    def __init__(self,name,balance):
        self.__name=name
        if balance<0:
            raise ValueError("Balance cannot be negative")
        self.__history=[]
        if balance>0:
            self.__balance=balance
            self.__history.append(f"Initial Deposit: {balance}")

    def deposit(self,amount):
        self.__balance+=amount
        self.__history.append(f"Deposited: {amount}. New Balance: {self.__balance}")
    def withdraw(self,amount):
        if amount>self.__balance:
            print("Insufficient Balance")
        elif amount<=0:
            print("Invalid Amount")
        else:
            self.__balance-=amount
            self.__history.append(f"Withdrawn: {amount}. New Balance: {self.__balance}")
    def get_balance(self):
        return self.__balance
    def show_history(self):
        if not self.__history:
            print("No transactions yet.")
            return
        print(f"Transaction History for {self.__name}:")
        for transaction in self.__history:
            print(transaction)



ali=BankAccount("ali",1000)
ali.deposit(500)
ali.withdraw(200)
print(ali.get_balance())
ali.show_history()
