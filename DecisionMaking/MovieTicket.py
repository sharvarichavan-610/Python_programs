child_price=100
adult_price=200
cs_price=150
ticket_price=0
weekend_charges=100

age = int(input("Enter Your Age"))
if age>0 and age<=100:
    day=int(input("Enter the DAY"))

    if age>0 and age < 18:
        ticket_price = child_price
    elif age>=18 and age <60:
        ticket_price = adult_price

    elif age >= 60 and age <100:
        ticket_price= cs_price

    if 6<=day<=7:
        print("Ticket Price is:", ticket_price+weekend_charges)

    else:
        print("Ticket Price is", ticket_price)


else:
    print("Invalid Age")