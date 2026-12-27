# ATM PROJECT
balance=10000
trancitions=[]

while True:
    print("\n==========ATM MENU===========")
    print("1.check balance:")
    print("2.deposited amount:")
    print("3.withdraw amount:")
    print("4.mini statement:")
    print("5.exit:")

    choice=int(input("enter your choice:"))

    if choice==1:
        print("balance:",balance)

    elif choice==2:
        amount=int(input("enter deposited amount:"))

        if amount > 0:
            balance+=amount
            trancitions.append("deposited:" +str(amount))

            print("money deposited successfully:")
            print("current balance:",balance)
        else:
            print("invalid amount:")

    elif choice==3:
        amount=int(input("enter withdraw amount:"))

        if amount>0 and amount<=balance:
            balance=balance-amount
            trancitions.append("withdraw:" +str(amount))

            print("money withdraw successfully:")
            print("available balance:",balance)
        else:
            print("insufficient balance or invalid amount:")

    elif choice==4:
        print("\n=====MINISTATEMENT=====")
        if len(trancitions)==0:
            print("not yet trancition!")
        else:
            for trancition in trancitions:
                print(trancition)
        print("available balance:",balance)
    elif choice==5:
        print("thank you using atm!")
        break
    else:
        print("invalid choice:")
