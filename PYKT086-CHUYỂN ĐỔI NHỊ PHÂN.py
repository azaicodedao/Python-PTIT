tmp = "0123456789ABCDEF"


def binary_to_octal(s):
    ans = []
    while len(s) % 3 != 0:
        s = "0" + s
    for i in range(0, len(s), 3):
        ans.append(tmp[int(s[i : i + 3], 2)])
    print("".join(ans))


def binary_to_hex(s):
    ans = []
    while len(s) % 4 != 0:
        s = "0" + s
    for i in range(0, len(s), 4):
        ans.append(tmp[int(s[i : i + 4], 2)])
    print("".join(ans))


def binary_to_4(s):
    ans = []
    while len(s) % 2 != 0:
        s = "0" + s
    for i in range(0, len(s), 2):
        ans.append(tmp[int(s[i : i + 2], 2)])
    print("".join(ans))


f = open("DATA.in", "r")
t = int(f.readline().strip())
# t = int(input())
for _ in range(t):
    a = int(f.readline().strip())
    b = f.readline().strip()
    # a = int(input())
    # b = input()
    if a == 8:
        binary_to_octal(b)
    elif a == 2:
        print(b)
    elif a == 4:
        binary_to_4(b)
    else:
        binary_to_hex(b)
    print()
