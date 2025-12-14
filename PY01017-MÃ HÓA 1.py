t = int(input())
while t:
    t-=1
    s = input()
    ans=''
    x = s[0]
    cnt = 0
    for i in s:
        if x == i:
            cnt +=1
        else:
            ans += str(cnt) + x
            x = i
            cnt = 1
    ans+= str(cnt) + x
    print(ans)
   