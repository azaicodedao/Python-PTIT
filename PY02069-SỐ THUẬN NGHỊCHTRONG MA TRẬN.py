def thuan_nghich(n):
    if len(n) < 2:
        return False
    return n == n[::-1]


n, m = map(int, input().split())
a = [[int(i) for i in input().split()] for _ in range(n)]
ans = 0
ok = 1
for i in range(n):
    for j in range(m):
        if ans < a[i][j] and thuan_nghich(str(a[i][j])):
            ans = a[i][j]
            ok = 0
if ok:
    print("NOT FOUND")
else:
    print(ans)
    for i in range(n):
        for j in range(m):
            if ans == a[i][j]:
                print(f"Vi tri [{i}][{j}]")
