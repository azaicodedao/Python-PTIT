def dfs(u):
    vs[u] = 1
    for x in ke[u]:
        if vs[x] == 0:
            dfs(x)


ke = {}
t = int(input())
for _ in range(t):
    n, m, u, v = map(int, input().split())
    ke.clear()
    for i in range(1, n + 1):
        ke[i] = []
    for _ in range(m):
        x, y = map(int, input().split())
        ke[x].append(y)
    cnt = 0
    for i in range(1, n + 1):
        if i != u and i != v:
            vs = [0] * (n + 1)
            vs[i] = 1
            dfs(u)
            if vs[v] == 0:
                cnt += 1
    print(cnt)
