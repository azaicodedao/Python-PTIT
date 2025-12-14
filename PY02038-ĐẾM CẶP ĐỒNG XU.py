n = int(input())
m = [list(input()) for _ in range(n)]
h = [0] * n
c = [0] * n
for i in range(n):
    for j in range(n):
        if m[i][j] == "C":
            h[j] += 1
            c[i] += 1
cnt = 0
for i in range(n):
    cnt += c[i] * (c[i] - 1) // 2 + h[i] * (h[i] - 1) // 2
print(cnt)
