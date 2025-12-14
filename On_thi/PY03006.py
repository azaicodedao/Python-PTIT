t = int(input())
ds = {}
for _ in range(t):
    a = input().lower() + " "  # them khoang trong cuoi de luu tu khong co dau ket thuc
    s = ""
    for x in a:
        if x.isalpha():
            s += x
        elif s != "":
            if s not in ds:
                ds[s] = 1
            else:
                ds[s] += 1
            s = ""
a = sorted(ds.items(), key=lambda x: (-x[1], x[0]))
for x in a:
    print(x[0], x[1])
