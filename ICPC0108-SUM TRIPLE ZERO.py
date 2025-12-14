t =  int(input())
while t:
    t-=1
    n = int(input())
    list1 = list(map(int,input().split()))
    list1.sort()
    s = 0
    for i in range(n-2):
        l = i+1
        r = n-1
        x = list1[i]
        while l < r:
            if x+list1[l]+list1[r] == 0: 
                s+=1
                l+=1
            elif x+list1[l]+list1[r] < 0:
                l+=1
            else:
                r-=1
    print(s)