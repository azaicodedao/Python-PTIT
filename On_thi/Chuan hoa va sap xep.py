f = open("DANHSACH.in", "r")
a = f.readlines()
ds = []
for x in a:
    s = " ".join(i.capitalize() for i in x.strip().split())
    ds.append(s)
ds.sort()
for x in ds:
    print(x)
