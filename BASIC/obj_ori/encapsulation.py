class Atm:

    def __init__(self,balance = 0):
        # x = int(input("enter the balance : "))
        self.balance = balance




    def deposit(self, amount):
        self.balance += amount
        print(f"after the update of balance : {amount}")
        return amount

    def withdraw (self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f"withdraw {amount} new balance : {self.balance}")

        else :
            print("insufficient balance ")
        return amount

    def bal(self, balance):
        self.balance = balance
        print(self.balance)
def main():
    initial_balance = 10000
    a = Atm (initial_balance)
    print("1, Deposit "
          "2, Withdraw "
          "3, Balance ")
    user = eval(input("enter the choice : "))

    if user == 1:

        usr = int(input ("enter the amount to deposit : "))
        print(f"before the update : {initial_balance}")
        print(f"Deposited amount is :  {a.deposit(usr)}")



    elif user == 2 :

        usr = int(input ("enter the amount to deposit : "))
        print(f"before the update : {initial_balance}")
        print(f"withdrawn amount is :  {a.withdraw(usr)}")


    elif user == 3:
        # print(f"the balance amount is : {a.bal}")
        return a.bal

if __name__ == "__main__":
    main ()