t = int(input())
s = list(int(i) for i in input().split())
s.sort()
cnt = 1000000
for i in s:
    tmp = 0
    for j in s:
        tmp += abs(j - i)
    if cnt > tmp:
        x = i
        cnt = tmp
print(cnt, x)
