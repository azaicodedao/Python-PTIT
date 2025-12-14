t = int(input())
for _ in range(t):
    n = int(input())
    s = [int(i) for i in input().split()]
    a = set(s)
    for i in a:
        if s.count(i) % 2:
            print(i)
            break
