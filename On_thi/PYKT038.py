a = input()
while len(a) % 3 != 0:
    a = "0" + a
for i in range(0, len(a), 3):
    print(int(a[i : i + 3], 2), end="")
