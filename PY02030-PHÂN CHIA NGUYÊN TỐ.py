import math


def nt(n):
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(math.sqrt(n)) + 1, 2):
        if n % i == 0:
            return False
    return True


n = int(input())
a = [int(i) for i in input().split()]
b = []
for i in a:
    if i not in b:
        b.append(i)
check = 0
for i in range(len(b)):
    if nt(sum(b[: i + 1])) and nt(sum(b[i + 1 :])):
        print(i)
        check = 1
        break
if check == 0:
    print("NOT FOUND")
