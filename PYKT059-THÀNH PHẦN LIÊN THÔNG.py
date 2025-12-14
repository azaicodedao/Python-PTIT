n, m, x = map(int, input().split())


def dfs(u, edg, vs):
    vs[u] = 1
    for x in edg[u]:
        if vs[x] == 0:
            dfs(x, edg, vs)


edg = {}
for i in range(1, n + 1):
    edg[i] = []
for _ in range(m):
    y, z = map(int, input().split())
    edg[z].append(y)
    edg[y].append(z)
vs = [0] * (n + 1)
dfs(x, edg, vs)
for i in range(1, n + 1):
    if vs[i] == 0:
        print(i)
