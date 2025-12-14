from math import*
t = int(input())
def isPrime(n):
    if n < 2: return False
    if n == 2: return True
    if n % 2== 0: return False
    for i in range (3 , int(sqrt(n))+1, 2):
        if n % i == 0: return False
    return True

def check(s):
    cnt = 0
    for i in s:
        if i =='2' or i == '3' or i == '5' or i == '7' : cnt+=1
    return cnt > len(s) - cnt
while t:
    t-=1
    n = input()
    if check(n) and isPrime(len(n)): print("YES")
    else: print("NO")