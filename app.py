import calc as ca

USER_DICT={
    "name": "John Doe",
    "pin": 1234 ,
    "acc.no": 1234567890 ,
    "balance": 10000
  }


def user_info():
    if USER_DICT.get("acc.no"):
        print("Account number is ", USER_DICT["acc.no"])   
    else:
        print("Account number is not registered in our Database please visit home branch")


def check_balance():
    return USER_DICT["balance"]

def withdraw(amount):
    total_amount= ca.withdraw(amount,USER_DICT["balance"])
    if total_amount is not False:
        USER_DICT["balance"]=total_amount
        return total_amount
    else:
        return("Insufficient Amount")

def deposit(amount):
    total_amount= ca.deposit(amount,USER_DICT["balance"])
    USER_DICT["balance"]=total_amount
    return USER_DICT["balance"]

def main():
    print("Welcome to BSI ATM......")
    print("Please insert the pin")
    confirm = int(input("Please press 1 and confirm once you insert the card:"))
    if confirm == 1:
        print("Card inserted")
        card_pin=int(input("Please Enter the pin: "))
        if card_pin==USER_DICT["pin"]:
            print("Hi, Mr/Mrs ",USER_DICT["name"])
            print("User_Infos....." )
            user_info()
            choice_1=input("Do you want to deposit the amount").lower()
            if choice_1=="yes" or choice_1=='y':
                deposit_amount=int(input("Enter the Amount to deposit"))
                print("Amount deposited successfully and The Balance is :",deposit(deposit_amount))
            choice_2=input("Do you want to check the balance:").lower()
            if choice_2=="yes" or choice_2=="y":
                print("Total Account Balance: ",check_balance())
            choice_3=input("Do you want to withdraw the amount").lower()
            if choice_3 =="yes" or choice_3=="y":
                withdraw_amount=int(input("Enter the amount that to be Withdraw"))
                print("Total balance after withdrawal:",withdraw(withdraw_amount))
        else:
            print("Enter Valid pin number")
    else:
        print("Insert valid Card")



if __name__=="__main__":
    main()