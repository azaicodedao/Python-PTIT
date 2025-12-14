n, m = map(int, input().split())
a = [[int(i) for i in input().split()] for _ in range(n)]
vs = [[0] * (m) for _ in range(n)]
indx = [-1, -1, -1, 0, 0, 1, 1, 1]
indy = [-1, 0, 1, -1, 1, -1, 0, 1]
cnt = 0
for i in range(n):
    for j in range(m):
        if a[i][j] == -1:
            for k in range(8):
                if (
                    0 <= i + indx[k] < n
                    and 0 <= j + indy[k] < m
                    and vs[i + indx[k]][j + indy[k]] == 0
                ):
                    cnt += a[i + indx[k]][j + indy[k]]
                    vs[i + indx[k]][j + indy[k]] = 1
print(cnt)
