# Dung file STRING.in
f = open("STRING.in", "r")
t = int(f.readline())
for _ in range(t):
    a = f.readline().strip()
    s = f.readline().strip()
    for i in range(len(a) - len(s) + 1):
        if a[i : i + len(s)] == s:
            print(i + 1, end=" ")
    print()
