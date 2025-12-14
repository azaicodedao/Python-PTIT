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


n, m = map(int, input().split())
a = [[int(i) for i in input().split()] for _ in range(n)]
nto = 0
for i in range(n):
    for j in range(m):
        if nt(a[i][j]) and a[i][j] > nto:
            nto = a[i][j]
if nto:
    print(nto)
    for i in range(n):
        for j in range(m):
            if a[i][j] == nto:
                print(f"Vi tri [{i}][{j}]")
else:
    print("NOT FOUND")
