from math import*
def isPrime(n):
    if n < 2: return False
    if n == 2 : return True
    if n %2 == 0: return False
    for i in range (3 , int(sqrt(n))+1, 2):
        if n % i == 0: return False
    return True
def check(n):
    if isPrime(int(n[len(n) - 3 :])) and isPrime(int(n[0 : 3])) : return True
    return False
t = int(input())
while t:
    t-=1
    n = input()
   
    if check(n) : print("YES")
    else: print("NO")
