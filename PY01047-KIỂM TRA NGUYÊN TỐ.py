from math import*
t = int(input())
def isPrime(n):
    if n < 2: return False
    if n == 2: return True
    if n % 2 == 0: return False
    for i in range (3 , int(sqrt(n))+1, 2):
        if n % i == 0: return False
    return True
while t:
    t-=1
    n = input()
    if isPrime(int(n[len(n)-4 :])):
        print("YES")
    else: print("NO")
