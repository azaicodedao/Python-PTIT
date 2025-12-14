n, m = map(int, input().split())
a = [[int(i) for i in input().split()] for _ in range(n)]
min_x = 10000
max_x = 0
for i in range(n):
    max_x = max(max_x, max(a[i]))
    min_x = min(min_x, min(a[i]))
key = max_x - min_x
ok = 1
for i in range(n):
    if key in a[i]:
        ok = 0
        break
if ok:
    print("NOT FOUND")
else:
    print(key)
    for i in range(n):
        for j in range(m):
            if a[i][j] == key:
                print(f"Vi tri [{i}][{j}]")
