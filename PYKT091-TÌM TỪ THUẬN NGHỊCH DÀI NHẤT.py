f = open("VANBAN.in", "r")

a = {}
s = 0
for line in f:
    tmp = line.split()
    for x in tmp:
        if x == x[::-1]:
            if len(x) > s:
                a.clear()
                a[x] = 1
                s = len(x)
            elif len(x) == s:
                if x not in a:
                    a[x] = 1
                else:
                    a[x] += 1
for x in a.items():
    print(x[0], x[1])
