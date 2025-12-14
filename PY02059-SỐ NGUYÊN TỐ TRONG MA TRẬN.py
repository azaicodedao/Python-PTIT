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
max_nt = 0
for i in range(n):
    for j in range(m):
        if a[i][j] > max_nt and nt(a[i][j]):
            max_nt = a[i][j]
if max_nt == 0:
    print("NOT FOUND")
else:
    print(max_nt)
    for i in range(n):
        for j in range(m):
            if a[i][j] == max_nt:
                print(f"Vi tri [{i}][{j}]")
