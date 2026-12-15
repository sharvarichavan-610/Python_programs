# a = input("enter a number")
# print(a)
# print(type(a))

# a=int(input("enter 1st number"))
# b =float(input("enter the 2nd number"))
# print(a)
# print(type(a))
# print(b)
# print(type(b))

#! Area of Triangle

# breath = int(input("enter the Breath"))
# height = int(input("enter the height"))
# AOT = breath*height

# print("Area of Triangle" , AOT)

#! Check Grade

# marks = int(input("Enter the Marks"))
# if marks >= 90 and marks <=100:
#     print("A")

# elif marks >=80 and marks <=90:
#     print("B")

# elif marks >=70 and marks <=80:
#     print("C")

# elif marks >=60 and marks <=70:
#     print("Pass")

# elif marks >=0 and marks <=60:
#     print("Fail")

# else:
#     print("Invalid Input")

    #! Bank Balance

    # bank_balance = 5000

    # amt = int(input("Enter the Amount to Withdrawl: "))

    # if bank_balance >= amt:
    #     bank_balance = bank_balance - amt
    #     print("Amount Withdrawl Successfully and Reamning balance is:", bank_balance)
       

    # else:
    #     print("Insufficient Bank Balance")


bank_balance = 5000

amt = int(input("Enter the Amount to Withdraw: "))

if bank_balance >= amt:
    bank_balance = bank_balance - amt
    print("Amount Withdrawn Successfully. Remaining Balance:", bank_balance)

else:
    print("Insufficient Bank Balance")