from math import*
def isPrime(n):
    if n < 2: return False
    if n == 2: return True
    if n % 2== 0: return False
    for i in range (3 , int(sqrt(n))+1, 2):
        if n % i == 0: return False
    return True
t = int(input())
while t:
    t-=1
    n = input()
    sum = 0
    for i in n :
        sum+= int(i)
    if isPrime(sum) : print("YES")
    else: print("NO")