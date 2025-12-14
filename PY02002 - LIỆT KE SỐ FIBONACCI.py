t = int(input())
fibo = [1, 1, 2]
for i in range (3,93):
    fibo.append(int(fibo[i-1]) + int(fibo[i-2]) )
while t:
    t-=1
    n,m = map(int,input().split())
    for i in range(n-1,m):
        print(fibo[i], end=" ")
    print()