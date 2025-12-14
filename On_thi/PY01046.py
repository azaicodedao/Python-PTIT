def Thap(n, a, b, c):
    if n == 1:
        print(f"{a} -> {c}")
    else:
        Thap(n - 1, a, c, b)
        print(f"{a} -> {c}")
        Thap(n - 1, b, a, c)


n = int(input())
Thap(n, "A", "B", "C")
