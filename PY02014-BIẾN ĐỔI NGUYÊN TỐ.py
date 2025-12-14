import math

nt = []


def check_NT(n):
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(math.sqrt(n) + 1), 2):
        if n % i == 0:
            return False
    return True


for i in range(10000):
    if check_NT(i):
        nt.append(i)

n = int(input())
s = [int(i) for i in input().split()]
s.sort()
cnt = 0
ind = 0
for i in s:
    tmp = 10000
    for j in nt:
        tmp = min(tmp, abs(i - j))
    cnt = max(tmp, cnt)
print(cnt)
