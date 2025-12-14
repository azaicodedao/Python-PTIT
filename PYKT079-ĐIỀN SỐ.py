t = int(input())
while t:
    t -= 1
    n = int(input())
    a = list(map(int, input().split()))
    max_a = max(a)
    min_a = min(a)
    cnt = 0
    for i in range(min_a, max_a + 1):
        if i not in a:
            cnt += 1
    print(cnt)
