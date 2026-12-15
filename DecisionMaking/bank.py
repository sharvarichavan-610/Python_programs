# bank_balance = 5000

# amt = int(input("Enter the Amount to Withdrawl: "))

# if bank_balance >= amt:
#     bank_balance = bank_balance - amt
#     print("Amount Withdrawl Successfully. Reamning balance is:", bank_balance)
       

# else:
#     print("Insufficient Bank Balance")

pin = 200506
bank_balance = 10000

passwd = int(input("Enter the password"))
if pin == passwd:
    amt = int(input("Enter the amount to Withdrawl"))

    if amt <= bank_balance:
        bank_balance = bank_balance - amt
        print("Amount Withdrawl Successfully")
        print("Your Bank Balance is:", bank_balance)

    else:
        print("Insufficient Balance")

else:
    print("Please Enter the Correct Pin")




    

