f = open("DATA.in", "r")
s = []
for line in f:
    for x in line.split():
        try:
            a = int(x)
            if a > 2147483647 or a < -2147483648:
                s.append(str(a))
        except:
            s.append(x)
print(" ".join(sorted(s)))
