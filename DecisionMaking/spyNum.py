def sum_of_digits(n):
    sum = 0
    while n > 0:
        digit = n%10
        sum = sum + digit
        n = n//10
    return sum

def product_of_digits(n):
    product = 1
    while n > 0:
        product = product * (n%10)
        n = n//10
    return product

def is_spy_number(n):
    if sum_of_digits(n)==product_of_digits(n):
        print(n,"is a spy number")

    else:
        print(n,"is not a spy number")


sum_of_digits(123)
product_of_digits(125)