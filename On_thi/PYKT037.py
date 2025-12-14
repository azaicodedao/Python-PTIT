abc = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def convert(a, b):
    s = ""
    while a:
        s += abc[a % b]
        a //= b
    return s[::-1]


t = int(input())
for i in range(t):
    a, b = map(int, input().split())
    print(convert(a, b))
