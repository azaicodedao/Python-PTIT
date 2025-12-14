def f(x, n):
    # So lan xh x vi tri n
    ans = 0
    for i in range(0, 10):
        m = 10**i
        if m > n:
            break
        h = n // m  # Tach 2 phan -> tach 3 phan
        # h // 10: Phan higher
        l = n % m  # Phan lower
        c = h % 10  # Phan current
        if c < x:
            ans += (h // 10) * m
        elif c == x:
            ans += (h // 10) * m + l + 1
        else:
            ans += (h // 10 + 1) * m
        if x == 0:
            ans -= m  # Tru so 0 o dau(vd: 01,02,..012,013)
    return ans


def digitsCount(x, l, r):
    return f(x, r) - f(x, l - 1)


t = int(input())
for _ in range(t):
    a, b = map(int, input().split())
    for i in range(10):
        print(digitsCount(i, a, b), end=" ")
    print()

# 145 -> 14 5 -> 1 4 5
# 135, dem 3 tai hang chuc: 10+5+1(1 la 130) = 1*10+5+1
# 145, dem 3 tai hang chuc: 10+10 = 20 (13*,3*)
# 145, dem 0: tru di chu so 0 hang tram =()
