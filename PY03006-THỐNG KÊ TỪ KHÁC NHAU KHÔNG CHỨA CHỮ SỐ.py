n = int(input())
m = {}
for _ in range(n):
    s = ""
    for i in input().lower() + " ":
        if i.isalpha():
            s += i
        elif s != "":
            if s in m:
                m[s] += 1
            else:
                m[s] = 1
            s = ""
m = sorted(m.items(), key=lambda x: (-x[1], x[0]))
for x in m:
    print(x[0], x[1])
