from math import*
def isPrime(n):
    if n < 2: return False
    if n == 2: return True
    if n % 2== 0: return False
    for i in range (3 , int(sqrt(n))+1, 2):
        if n % i == 0: return False
    return True
def check(s):
    sum = 0
    for i in s :
        sum+= int(i)
    if not(isPrime(sum)): return False
    for i in range(0,len(s)):
        if i % 2 == 0  and int(s[i]) % 2 == 1: return False
        if i % 2 == 1  and int(s[i]) % 2 == 0: return False
    return True
t = int(input())
while t:
    t-=1
    n = input()
   
    if check(n) : print("YES")
    else: print("NO")