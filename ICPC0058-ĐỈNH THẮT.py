def dfs(u, vs, a):
    vs[u] = 1
    for i in range(n + 1):
        if a[u][i] == 1 and vs[i] == 0:
            dfs(i, vs, a)


t = int(input())
while t:
    t -= 1
    n, m, u, v = map(int, input().split())
    a = [[0] * (n + 1) for _ in range(n + 1)]
    for i in range(m):
        x, y = map(int, input().split())
        a[x][y] = 1
    cnt = 0
    for i in range(n + 1):
        if i != u and i != v:
            vs = [0] * (n + 1)
            vs[i] = 1
            dfs(u, vs, a)
            if vs[v] == 0:
                cnt += 1
    print(cnt)
