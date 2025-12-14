def dfs(u):
    vs[u] = 1
    for x in ke[u]:
        if vs[x] == 0:
            dfs(x)


ke = {}
t = int(input())
for _ in range(t):
    ke.clear()
    n, m = map(int, input().split())
    for i in range(1, n + 1):
        ke[i] = []
    for i in range(m):
        x, y = map(int, input().split())
        ke[x].append(y)
        ke[y].append(x)
    ans = 0
    lt = 0
    for i in range(1, n + 1):
        vs = [0] * (1 + n)
        vs[i] = 1
        tmp = 0
        for j in range(1, n + 1):
            if vs[j] == 0:
                dfs(j)
                tmp += 1
        if lt < tmp:
            lt = tmp
            ans = i
    if lt == 1:
        print(0)
    else:
        print(ans)
