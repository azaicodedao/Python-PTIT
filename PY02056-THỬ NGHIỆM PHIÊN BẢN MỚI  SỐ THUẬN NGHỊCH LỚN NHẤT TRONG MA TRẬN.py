def thuannghich(n):
    s = str(n)[::-1]
    if len(s) > 1 and s == str(n):
        return True
    return False


n, m = map(int, input().split())
a = [list(map(int, input().split())) for _ in range(n)]
x = 0
for i in range(n):
    for j in range(m):
        if thuannghich(a[i][j]) and a[i][j] > x:
            x = a[i][j]

if x == 0:
    print("NOT FOUND")
else:
    print(x)
    for i in range(n):
        for j in range(m):
            if a[i][j] == x:
                print(f"Vi tri [{i}][{j}]")
