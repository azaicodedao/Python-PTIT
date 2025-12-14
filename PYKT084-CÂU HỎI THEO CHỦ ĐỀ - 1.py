n = int(input())
a = []
for i in range(n):
    s = input()
    if s == "":
        n += 1
        print(f"{a[0]}: {len(a)-1}")
        a.clear()
    else:
        a.append(s)
print(f"{a[0]}: {len(a)-1}")
