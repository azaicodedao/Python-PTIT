# k+1 > A//B >= k -> A/k >= B > A/(k+1) -> B >= A/(k+1)+1
# B >= 1 -> k <= A min
def check(p):
    for i in a:
        if int(i / p) == int(i / (p + 1)):
            return 0
    return 1


n = int(input())
a = [int(i) for i in input().split()]
x = min(a)
ans = 10**18
for i in range(1, x):
    if check(i):
        ans = min(ans, sum(a[j] // (i + 1) + 1 for j in range(n)))

print(ans)
