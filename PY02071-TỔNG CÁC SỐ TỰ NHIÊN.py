def Try(i, s, n, ans, a):
    if s == n:
        ans.append(f"({' '.join(a)})")
    if s > n:
        return
    for j in range(i, 0, -1):
        a.append(str(j))
        Try(j, s + j, n, ans, a)
        a.pop()


t = int(input())
for _ in range(t):
    ans = []
    a = []
    n = int(input())
    Try(n, 0, n, ans, a)
    print(len(ans))
    print(" ".join(ans))
    print()
