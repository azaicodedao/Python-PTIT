t = int(input())
for _ in range(t):
    n = int(input())
    segment = []
    for _ in range(n):
        x1, x2 = map(int, input().split())
        segment.append((x1, x2))

    segment.sort(key=lambda x: (x[1]))

    end = -1
    cnt = 0
    for x1, x2 in segment:
        if x1 >= end:
            cnt += 1
            end = x2
    print(cnt)
