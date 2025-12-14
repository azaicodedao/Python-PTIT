from math import *


def isPrime(n):
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(sqrt(n) + 1)):
        if n % i == 0:
            return False
    return True


def checkPerfect(n):
    k = n[::-1]
    if (not isPrime(int(n))) or (not isPrime(int(k))):
        return False
    s = 0
    for x in n:
        if x != "2" and x != "3" and x != "5" and x != "7":
            return False
        s += int(x)
    if not isPrime(s):
        return False
    return True


t = int(input())
while t:
    t -= 1
    n = input()
    if checkPerfect(n):
        print("Yes")
    else:
        print("No")
