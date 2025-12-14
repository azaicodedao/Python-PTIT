from math import*

t = int(input())

def isPrime(n):
    if n < 2:
        return False
    for i in range(2, int (sqrt(n))+1):
        if n % i == 0:
            return False
    return True

while t > 0 :
    t -= 1
    n = int(input())
    cnt = 0
    for i in range(1, n):
        if gcd(n, i) == 1:
           cnt += 1
    if isPrime(cnt):
        print("YES")
    else:
        print("NO")
