n = int(input())
s = [[int(i) for i in input().split()] for _ in range(n)]
a = []
if n == 2:
    for i in range(n):
        a.append(s[1][0] // 2)
else:
    a.append((s[1][0] + s[2][0] - s[1][2]) // 2)
    for i in range(1, n):
        a.append(s[i][0] - a[0])
print(*a)


# a[1]+a[0] -> s0
# a[2]+a[0]-> s1 a[2] + a[1] -> s2
# a[3]+a[0]-> s3 a[3]+a[1] -> s4 a[3] + a[2] -> s5

# a[0] = s[0]+s[1]-s[2] // 2
