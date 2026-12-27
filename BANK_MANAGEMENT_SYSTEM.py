# bank management system 
# Create Account
# Deposit Money
# Withdraw Money
# Check Balance
# Account Details
# Exit
class bankacccount():
    def __init__(self,name,acc_no,balance):

        self.name=name
        self.acc_no=acc_no
        self.__balance=balance

    def deposit(self,amount):
        if amount>0:
            self.__balance+=amount
            print(f"amount deposited successfully !")

        else:
            print(f"invalid amount !")

    def withdraw(self,amount):
        if amount>0 and amount<=self.__balance:
            self.__balance-=amount
            print(f"amount withdraw successfully !")
            
        else:
            print(f"invalid amount !")

    def check_balance(self,):
        print(f"available balance:",self.__balance)

    def account_details(self,):
        print("name:",self.name)
        print("account_number:",self.acc_no)
        print("balance:",self.__balance)

accounts={}

while True:
    print("\n=====BANK MANAGEMENT SYSTEM======")
    print("1.create account")
    print("2.deposit money")
    print("3.withdraw money")
    print("4.check balance")
    print("5.account details")
    print("6.exit")

    choice=int(input("enter your choice:"))

    if choice==1:

        name=input("enter your name:")
        acc_no=input("enter account_number:")

        if acc_no not in accounts:
            balance=float(input("enter balance "))

            if balance>=0:
                accounts[acc_no]=bankacccount(name,acc_no,balance)
                print(f"accont created succesfully ")
            else:
                print("amount invalid ")

        else:
            print("account alrady exists ")

    elif choice==2:

        acc_no=input("enter account_number:")
        if acc_no in accounts:

            amount=float(input("enter deposited amount "))
            accounts[acc_no].deposit(amount)
            # print("amount deposited succesfully ")

        else:
            print("amount not found ")

    elif choice==3:

        acc_no=input("enter account_number:")

        if acc_no in accounts:
            amount=float(input("enter witdraw amount "))
            accounts[acc_no].withdraw(amount)

            # print("amount withdrawn succesfully ")
        else:
            print("amount not found ")

    elif choice==4:
        acc_no=input("enter account_number:")

        if acc_no in accounts:

            accounts[acc_no].check_balance()

        else:
            print("account not found ")

    elif choice==5:
        acc_no=input("enter account_number:")

        if acc_no in accounts:

            accounts[acc_no].account_details()

        else:
            print("account not found ")

    elif choice==6:
        print("THANK YOU VISIT AGAIN !")
        break

    else:
        print("invalid choice !")