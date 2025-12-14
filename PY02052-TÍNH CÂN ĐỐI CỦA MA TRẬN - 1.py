n = int(input())
s = [[int(i) for i in input().split()] for _ in range(n)]
k = int(input())
a = b = 0
for i in range(n):
    for j in range(n):
        if j < i:
            a += s[i][j]
        if j > i:
            b += s[i][j]
if abs(a - b) > k:
    print("NO", abs(a - b), sep="\n")
else:
    print("YES", abs(a - b), sep="\n")
