# Quy hoach dong
t = int(input())
for _ in range(t):
    n = int(input())
    a, b = [0] * n, [0] * n
    f = [1] * n  # do dai toi thieu = 1
    ans = 1
    for i in range(n):
        a[i], b[i] = map(float, input().split())

    for i in range(n):
        for j in range(i):
            if a[i] > a[j] and b[i] < b[j]:
                f[i] = max(f[i], f[j] + 1)
        ans = max(ans, f[i])
    print(ans)
