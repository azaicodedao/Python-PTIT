from math import*
def isPrime(n):
    if n < 2: return False
    if n == 2 : return True
    if n %2 == 0: return False
    for i in range (3 , int(sqrt(n))+1, 2):
        if n % i == 0: return False
    return True
def check(n):
    for i in range(0, len(n)):
        if isPrime(i):
            if n[i] not in '2357': return False
        else:
            if n[i] in '2357' : return False
    return True
t = int(input())
while t:
    t-=1
    n = input()
   
    if check(n) : print("YES")
    else: print("NO")
