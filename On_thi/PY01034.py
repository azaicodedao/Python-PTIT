t = int(input())
for _ in range(t):
    a = list(input())
    n = len(a)
    x = n - 2
    while x > -1 and a[x] <= a[x + 1]:
        x -= 1
    if x == -1:
        print(-1)
        continue
    best = "-1"
    ind = -1
    for i in range(x + 1, n):
        if a[i] < a[x] and a[i] > best:
            best = a[i]
            ind = i
    if ind == -1:
        print(-1)
        continue
    a[x], a[ind] = a[ind], a[x]
    if a[0] == "0":
        print(-1)
    else:
        print("".join(a))
