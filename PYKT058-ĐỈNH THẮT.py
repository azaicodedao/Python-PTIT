def dfs(u, vs, edg):
    vs[u] = 1
    for x in edg[u]:
        if vs[x] == 0:
            dfs(x, vs, edg)


t = int(input())
for _ in range(t):
    n, m, u, v = map(int, input().split())
    edg = {}
    for i in range(1, n + 1):
        edg[i] = []
    for i in range(m):
        x, y = map(int, input().split())
        edg[x].append(y)
    cnt = 0
    for i in range(1, n + 1):
        if i != u and i != v:
            vs = [0] * (n + 1)
            vs[i] = 1
            dfs(u, vs, edg)
            if vs[v] == 0:
                cnt += 1
    print(cnt)
