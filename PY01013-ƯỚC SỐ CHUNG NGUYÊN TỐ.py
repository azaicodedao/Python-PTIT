from math import*
t = int(input())
def S(n):
    s = 0
    while n > 0:
        s+=n%10
        n//=10
    return s

def isPrime(n):
    if n < 2: return False
    for i in range(2,int(sqrt(n))+1):
        if n % i == 0:
            return False
    return True

while t:
    t-=1
    a,b =map(int,input().split())
    c = gcd(a, b)
    if isPrime(S(c)):
        print("YES")
    else:
        print("NO")
