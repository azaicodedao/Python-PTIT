n = int(input())
a = [list(map(int,input().split())) for _ in range(n)]
k  = int (input())
a1 = 0
a2 = 0
for i in range(n-1):
    x = i
    y = 0
    while  y <= i and x >= 0:
        a1+= a[x][y]
        x-=1
        y+=1
for i in range(1,n):
    x = i
    y = n-1
    while y >= i and x < n:
        a2+= a[x][y]
        x+=1
        y-=1
x = abs(a1-a2)
if k >= x: 
    print('YES')
    print(x)
else:
    print('NO')
    print(x)

