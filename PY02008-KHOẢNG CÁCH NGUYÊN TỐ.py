from math import*
def isPrime(n):
    if n < 2: return False
    if n== 2: return True
    if n % 2== 0: return False
    for i in range(3, int(sqrt(n))+1,2):
        if n % i == 0: return False
    return True
Prime = list()

Prime.append(2)
for i in range (3,8000,2):
    if isPrime(i): Prime.append(i)
n, x = map(int,input().split())
print(x,end=' ')
for i in range(n):
    print(x+Prime[i],end=' ')
    x+=Prime[i]
