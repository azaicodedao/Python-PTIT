t = int(input())
for _ in range(t):
    n, m = map(int, input().split())
    a = [int(i) for i in input().split()]
    x = a.index(max(a))
    a.insert(x, m)
    ans1 = []
    ans2 = []
    for i in a:
        if i < 0:
            ans1.append(i)
        else:
            ans2.append(i)
    a = ans1 + ans2
    print(*a)
