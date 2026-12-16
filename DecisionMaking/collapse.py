def collatz(num):
    count=0
    while num!=1:
        if num%2==0:
            num = num//2

        else:
            num=(3*num)+1
        count=count+1
    return count

print(collatz(6))
        
        