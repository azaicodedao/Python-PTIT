from math import *

def isPrime(n):
    if n < 2: return False
    if n == 2 : return True
    if n % 2==0: return False
    for i in range (3,int(sqrt(n))+1, 2):
        if n % i == 0 : return False
    return True
def check1(n):
    if not isPrime(n): return False
    elif str(n) == str(n)[::-1]: return False
    elif not isPrime(int(str(n)[::-1])): return False
    return True
t = int(input())
while t:
    used = [0]*1000001 
    t-=1
    n = int(input())
    for i in range(2,n):
        if used[i] == 0 and used[int(str(i)[::-1])] == 0  and int(str(i)[::-1]) < n and check1(i) :
            print(i,int(str(i)[::-1]),end=" ")
            used[i] = used[int(str(n)[::-1])] = 1
    print()
    