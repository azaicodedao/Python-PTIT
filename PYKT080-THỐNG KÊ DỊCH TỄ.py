dx = [-1, 0, 1, -1,1,-1,0,1 ]
dy = [-1, -1, -1, 0, 0, 1, 1, 1]
m,n = map(int,input().split())

a = [list(map(int,input().split())) for _ in range(m)]
visit = [[False]*n for _ in range(m)]
cnt = 0
for i in range(m):
    for j in range(n):
        if a[i][j] == -1:
            for k in range (8):
                i1 = i + dx[k]
                j1 = j + dy[k]
                if i1 >= 0 and i1 < m and j1 >= 0 and j1 < n and a[i1][j1] != -1 and visit[i1][j1] == False :
                    cnt += a[i1][j1]
                    visit[i1][j1] = True
print(cnt)