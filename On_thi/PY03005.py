t, k = map(int, input().split())
ds = {}
for i in range(t):
    s = ""
    for x in input().lower() + " ":
        if x.isalpha() or x.isdigit():
            s += x
        elif s != "":
            if s not in ds:
                ds[s] = 1
            else:
                ds[s] += 1
            s = ""
a = sorted(ds, key=lambda x: (-ds[x], x))
for x in a:
    if ds[x] < k:
        break
    else:
        print(x, ds[x])
