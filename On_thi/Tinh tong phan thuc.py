t = int(input())
for _ in range(t):
    n = int(input())
    ans = 0
    if n % 2:
        for i in range(0, n // 2 + 1):
            ans += (-1) ** (i) * 1 / (2 * i + 1)
    else:
        for i in range(0, n // 2):
            ans += (-1) ** i * 1 / (2 * i + 2)
    print(f"{ans:.5f}")
