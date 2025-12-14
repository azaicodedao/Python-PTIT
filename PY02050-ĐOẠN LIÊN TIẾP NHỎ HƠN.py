t = int(input())
while t:
    t-=1
    n = int(input())
    a = list(map(int,input().split()))
    b = []
    c = [0]*n
    for i in range(n):
        while(len(b)!=0 and a[b[-1]] <= a[i]):
            b.pop()
        if len(b) != 0 : c[i] = i- b[-1]
        else:
            c[i] = i+ 1
        b.append(i)
    print(*c)