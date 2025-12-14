n = int(input())
a = [list(map(int,input().split())) for _ in range(n)]
k  = int (input())
a1 = 0
a2 = 0
for i in range(n):
    for j in range(n):
        if i < j : a1+= a[i][j]
        if i > j: a2 += a[i][j]
if k > abs(a2 - a1): 
    print('YES')
    print(abs(a2-a1))
else: 
    print('NO')
    print(abs(a2-a1))