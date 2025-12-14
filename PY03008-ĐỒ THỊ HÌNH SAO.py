t = int(input())
edg = {}
for _ in range(t - 1):
    x, y = map(int, input().split())
    if x not in edg:
        edg[x] = []
    if y not in edg:
        edg[y] = []
    edg[x].append(y)
    edg[y].append(x)
ok = 0
for x in edg.items():
    if len(x[1]) == t - 1:
        ok = 1
        break
if ok:
    print("Yes")
else:
    print("No")
# khong can kiem tra cac canh co trung hay khong
