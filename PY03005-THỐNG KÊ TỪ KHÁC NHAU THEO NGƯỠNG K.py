n, k = map(int, input().split())
m = {}
for _ in range(n):
    s = ""
    for i in input().lower() + " ":
        if (i >= "a" and i <= "z") or ("9" >= i >= "0"):
            s += i
        elif s != "":
            if s in m:
                m[s] += 1
            else:
                m[s] = 1
            s = ""
m = sorted(m.items(), key=lambda x: (-x[1], x[0]))
for x in m:
    if x[1] >= k:
        print(x[0], x[1])
