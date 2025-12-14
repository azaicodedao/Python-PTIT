from itertools import*
n,k = map(int,input().split())
a = list(map(int, input().split()))
a = sorted(set(a))
for comb in combinations(a,k):
    print(*comb)