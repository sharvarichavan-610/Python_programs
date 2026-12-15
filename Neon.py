def neon(n):
    square = n*n
    sum=0

    while square>0:
        digit = square%10
        sum = sum+digit
        square = square//10

    if sum==n:
        print(n,"is a neon number")     

    else:
        print(n,"is not a neon number")

n=int(input("Enter a number: "))
neon(n)