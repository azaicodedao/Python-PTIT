n, k = map(int, input().split())
s = [int(i) for i in input().split()]
s.sort()
cnt = 1

for i in range(n - 1):
    if s[i + 1] - s[i] > k:
        cnt += 1
print(cnt)
