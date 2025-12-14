# Tinh tham so
def get(i):
    if i % 5 == 0:
        return 5
    return (i % 5) * pow(-1, i % 5 - 1)


t = int(input())
for _ in range((t)):
    n, k = map(int, input().split())
    m = 5 * k
    # a dùng đánh chỉ số từ 1
    a = [0] + list(map(int, input().split()))
    # p[i][j] = giá trị lớn nhất khi:
    # đã chọn đúng i phần tử  0 -> m
    # xem xét j phần tử đầu tiên của dãy 1 -> n
    dp = [[0] * (n + 1) for i in range(m + 1)]
    for i in range(1, m + 1):
        x = get(i)
        dp[i][i] = x * a[i] + dp[i - 1][i - 1]
        for j in range(i + 1, n + 1):
            dp[i][j] = max(
                dp[i][j - 1], x * a[j] + dp[i - 1][j - 1]  # bỏ qua a[j]  # chọn a[j]
            )
    print(dp[m][n])
