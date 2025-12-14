from math import*
def isPrime(n):
    if n < 2: return False
    if n == 2 : return True
    if n % 2==0: return False
    for i in range (3,int(sqrt(n))+1, 2):
        if n % i == 0 : return False
    return True
def check(n):
    if (isPrime(n) and isPrime(n+2) and isPrime(n+6)) or (isPrime(n) and isPrime(n+4) and isPrime(n+6)): return True
    return False
t = int(input())
while t:
    t-=1
    n = int(input())
    cnt = 0
    for i in range(1,n):
        if i+6 < n and check(i): cnt+=1
    print(cnt)
    