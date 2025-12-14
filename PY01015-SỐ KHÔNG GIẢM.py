t = int(input())
while t:
    t-=1
    s = input()
    ok = 1
    for i  in range(1,len(s)) :
        if s[i-1] > s[i]:
            ok = 0
            break
    if ok == 1:
        print("YES")
    else: print("NO")
