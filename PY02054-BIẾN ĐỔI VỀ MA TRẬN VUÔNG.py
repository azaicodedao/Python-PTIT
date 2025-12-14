n, m = map(int, input().split())
a = [[int(i) for i in input().split()] for _ in range(n)]
if n > m:
    d = []
    for i in range(n - m):
        if 2 * i < n:
            d.append(2 * i)
    for i in range(n):
        if i not in d:
            print(*a[i])
elif n < m:
    d = []
    for i in range(m - n):
        if 2 * i + 1 < m:
            d.append(2 * i + 1)
    for i in range(n):
        for j in range(m):
            if j not in d:
                print(a[i][j], end=" ")
        print()
else:
    for i in range(n):
        for j in range(m):
            print(a[i][j], end=" ")
        print()
