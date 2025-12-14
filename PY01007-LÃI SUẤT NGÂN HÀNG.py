t = int(input())
while t:
    t-=1
    s=input()
    n,x,m = map(float,s.split())
    y = 0
    while n < m:
        y+=1
        n=n*(1+x/100)
    print(y)
