t = int(input())
while t :
    t-=1
    cnt = 0
    tmp = 0
    n = int(input())
    pre = [0]*1000001
    a = list(map(int,input().split()))
    for x in a:
        pre[x] += 1
        if( cnt < pre[x]):
            cnt = pre[x]
            tmp = x
        if cnt == pre[x]:
            if x < tmp: tmp  =  x
    if( cnt > n//2): print(tmp)
    else: print('NO')