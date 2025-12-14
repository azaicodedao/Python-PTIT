t = int(input())

for _ in range(t):
    n, m, l = map(int, input().split())
    k = (l - 1) // 2
    a = [[0] * (m + 1)] * (n + 1)
    for i in range(1, n + 1):
        a[i] = [0] + [int(x) for x in input().split()]
    # Tinh Mang cong don 2 chieu
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            a[i][j] += a[i - 1][j] + a[i][j - 1] - a[i - 1][j - 1]
    # Tinh Kernel
    for i in range(1, n - l + 2):
        for j in range(1, m - l + 2):
            kernel = (
                a[i + l - 1][j + l - 1]
                - a[i - 1][j + l - 1]
                - a[i + l - 1][j - 1]
                + a[i - 1][j - 1]
            ) // (l * l)
            print(kernel, end=" ")
        print()
# Dung mang kernel se bi TLE
