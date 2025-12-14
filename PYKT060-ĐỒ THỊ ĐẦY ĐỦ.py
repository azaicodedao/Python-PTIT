# n = int(input())
# m = int(input())
# edg = {}
# for i in range(1,n+1):
#     edg[i] = []
# for i in range(m):
#     x,y = map(int,input().split())
#     edg[x].append(y)
#     edg[y].append(x)
def dfs(u):
    vs[u] = 1
    for i in ke[u]:
        if vs[i] == 0:
            dfs(i)


n = int(input())
m = int(input())
ke = []
for i in range(n + 1):
    ke.append([])
for i in range(m):
    x, y = map(int, input().split())
    ke[x].append(y)
    ke[y].append(x)
vs = [0] * (n + 1)
dfs(1)
cnt = 0
for i in range(1, n + 1):
    if vs[i] == 1:
        cnt += 1
if cnt == n:
    print("NO")
else:
    print("YES")
