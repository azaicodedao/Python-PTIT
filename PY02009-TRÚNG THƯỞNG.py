t = int(input())
while t:
    t-=1
    n = int(input())
    pre = [0]*1001
    tmp_pre = 0
    tmp_x = 0
    while n:
        n-=1
        x = int(input())
        pre[x]+=1
        if tmp_pre < pre[x]: 
            tmp_pre = pre[x]
            tmp_x = x
        if tmp_pre == pre[x]:
            if tmp_x > x: tmp_x = x
    print(tmp_x)
