t = int(input())
while t:
    t-=1
    n = int(input())
    
    while n % 7 != 0:
        n = n+ int(str(n)[::-1])
    print(n)