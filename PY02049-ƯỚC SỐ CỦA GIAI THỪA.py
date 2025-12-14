# x = (n/p) + (n/p2)+... vi mpo boi cua p dong them 1, p2 dong them 1,...
t = int(input())
for i in range(t):
    n, p = map(int, input().split())
    cnt = 0
    while n > 0:
        n //= p
        cnt += n
    print(cnt)
