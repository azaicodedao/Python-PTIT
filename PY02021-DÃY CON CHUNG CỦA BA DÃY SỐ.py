t = int(input())
for _ in range(t):
    ans = []
    n, m, k = map(int, input().split())
    a = [int(i) for i in input().split()]
    b = [int(i) for i in input().split()]
    c = [int(i) for i in input().split()]
    ind_a = 0
    ind_b = 0
    ind_c = 0
    while ind_a < n and ind_b < m and ind_c < k:
        if a[ind_a] == b[ind_b] and b[ind_b] == c[ind_c]:
            ans.append(a[ind_a])
            ind_a += 1
            ind_c += 1
            ind_b += 1
        elif a[ind_a] < b[ind_b]:
            ind_a += 1
        elif b[ind_b] < c[ind_c]:
            ind_b += 1
        elif c[ind_c] < a[ind_a]:
            ind_c += 1
    if len(ans):
        print(*ans)
    else:
        print("NO")
