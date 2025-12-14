from math import*
def isPrime(n):
    if n < 2: return False
    if n == 2 : return True
    if n %2 == 0: return False
    for i in range (3 , int(sqrt(n))+1, 2):
        if n % i == 0: return False
    return True
def check(n):
    cnt = 0
    if not(isPrime(len(n))): return False
    for i in n:
        if i =='2' or i == '3' or i == '5' or i == '7': cnt +=1
    if cnt <= len(n) - cnt : return False
    return True
t = int(input())
while t:
    t-=1
    n = input()
   
    if check(n) : print("YES")
    else: print("NO")
