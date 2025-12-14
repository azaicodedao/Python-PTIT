import sys
from collections import deque


t = int(input())

a = [[]] * 1000

for _ in range(t):
    n, m = map(int, input().split())
    for i in range(n):
        a[i] = list(map(int, input().split()))

    q = deque()
    res = [[0] * m for _ in range(n)]

    q.append((0, 0))

    while len(q):
        x, y = q.popleft()

        if x < n - 1:
            d = abs(a[x][y] - a[x + 1][y])
            if d and x + d < n and res[x + d][y] == 0:
                res[x + d][y] = res[x][y] + 1
                q.append((x + d, y))

        if y < m - 1:
            d = abs(a[x][y] - a[x][y + 1])
            if d and y + d < m and res[x][y + d] == 0:
                res[x][y + d] = res[x][y] + 1
                q.append((x, y + d))

        if x < n - 1 and y < m - 1:
            d = abs(a[x][y] - a[x + 1][y + 1])
            if d and x + d < n and y + d < m and res[x + d][y + d] == 0:
                res[x + d][y + d] = res[x][y] + 1
                q.append((x + d, y + d))

    print(res[n - 1][m - 1] if res[n - 1][m - 1] else -1)
