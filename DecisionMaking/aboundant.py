def sum_of_divisor(num):
    sum = 0
    for i in range(1,num//2+1):
        if num%i==0:
            sum = sum+i
    return sum

def cheking(num):
    sum = sum_of_divisor(num)