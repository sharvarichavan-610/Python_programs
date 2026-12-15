s1 = int(input("Enter the side 1"))
s2 = int(input("enter the side 2"))
s3 = int(input("enter the side 3"))

if s1==s2 and s1==s3 and s1==s3:
    print("Triangle is equilatral")

elif s1==s2 or s2==s3 or s1==s3:
    print("Triangle is Isoscale")

else:
    print("Triangle is Scalence")