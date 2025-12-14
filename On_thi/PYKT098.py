f = open("DATA.in", "r")
ans = []
for line in f:
    for x in line.split():
        try:
            a = int(x)
            if a > 2147483647 or a < -2147483648:
                ans.append(x)
        except:
            ans.append(x)
print(*sorted(ans))
