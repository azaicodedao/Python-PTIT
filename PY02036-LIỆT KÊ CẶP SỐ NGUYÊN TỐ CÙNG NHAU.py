from math import*
t = int(input())
a = list(map(int,input().split()))
a = sorted(a)

for i in range(t):
    for j in range (i+1,t):
        if gcd(a[i],a[j]) == 1:
            print(a[i],a[j])