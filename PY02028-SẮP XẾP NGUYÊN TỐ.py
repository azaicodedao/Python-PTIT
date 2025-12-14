import math


def NT(n):
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True


n = int(input())
s = [int(i) for i in input().split()]
nt = []
for i in s:
    if NT(i):
        nt.append(i)

nt.sort()
for i in s:
    if NT(i):
        print(nt[0], end=" ")
        nt.remove(nt[0])
    else:
        print(i, end=" ")
