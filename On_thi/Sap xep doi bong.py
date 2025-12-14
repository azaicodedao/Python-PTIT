ds = {}
t = int(input())
for _ in range(t):
    ds.update({input(): [int(i) for i in input().split()]})
a = sorted(ds, key=lambda x: (-ds[x][0], -ds[x][1], -ds[x][2]))
for x in a:
    print(x, *(ds[x]))
