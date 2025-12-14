while True:
    a = list(map(int,input().split()))
    cnt = 0
    if a == [0, 0, 0, 0]:
        break
    while True:
        cnt+=1
        b=[]
        for i in range(4):
            if i != 3:
                b.append(abs(a[i]- a[i+1]))
            else:
                b.append(abs(a[3]-a[0]))
        a = b
        if all( x == 0 for x in b): break
    print(cnt-1)
    

