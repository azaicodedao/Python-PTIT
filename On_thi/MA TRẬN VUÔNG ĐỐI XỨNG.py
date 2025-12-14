def check(a, n):
    x = a[0][0]
    for i in range(1, n):
        if a[i][i] != x:
            return False
    for i in range(n):
        if a[i][n - i - 1] != a[n - i - 1][i]:
            return False
    return True


n = int(input())
a = [[int(i) for i in input().split()] for _ in range(n)]
if check(a, n):
    print("YES")
else:
    print("NO")
