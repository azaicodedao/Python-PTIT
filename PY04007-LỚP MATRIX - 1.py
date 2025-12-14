class Matrix:
    def __init__(self, n,m, data):
        self.n = n
        self.m = m
        self.data = data
    def mul_transpose(self):
        res = [[0]*self.n for _ in range(self.n)]
        for i in range(self.n):
            for j in range (self.n):
                for k in range (self.m):
                    res[i][j] += self.data[i][k]* self.data[j][k]
        return res
t= int(input())
e = []
while True:
    try: e.extend(map(int,input().split()))
    except: break
i = 0
for x in range (t):
    n , m =e[i],e[i+1]
    i+=2
    data = [[0]*m for _ in range(n)]
    for x in range(n):
        for y in range (m):
            data[x][y] = e[i]
            i+=1
    matrix = Matrix(n,m,data)
    ans = matrix.mul_transpose()
    for row in ans:
        print(*row)
# phai co try moi AC