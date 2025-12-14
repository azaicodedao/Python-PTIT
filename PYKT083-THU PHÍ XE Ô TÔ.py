def price(loai, n):
    if loai == "Xe_con":
        if n == "5":
            return 10000
        elif n == "7":
            return 15000
    elif loai == "Xe_khach":
        if n == "29":
            return 50000
        elif n == "45":
            return 70000
    elif loai == "Xe_tai":
        return 20000


t = int(input())
ans = {}
for _ in range(t):
    a = input().split()
    if a[3] == "IN":
        if a[4] not in ans:
            ans[a[4]] = price(a[1], a[2])
        else:
            ans[a[4]] += price(a[1], a[2])
for x in ans:
    print(f"{x}: {ans[x]}")
