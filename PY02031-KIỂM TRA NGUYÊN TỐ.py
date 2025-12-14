from math import*
def isPrime(n):
    if n < 2 : return 0
    if n == 2: return 1
    if n % 2== 0 : return 0
    for i in range(3,int(sqrt(n))+1,2):
         if n % i == 0: return 0
    return 1

n,m=map(int,input().split())
a = [list(map(int,input().split())) for _ in range(n)]
for i in range(n):
     for j in range(m):
          a[i][j]= isPrime(a[i][j])
for i  in range(n):
        print(*a[i])