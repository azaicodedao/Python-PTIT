P="ABCDEFGHIJKLMNOPQRSTUVWXYZ_."
while 1:
    nhap = [str(i) for i in input().split()] #/ list
    k = int(nhap[0])
    if k == 0 :
        break
    s = nhap[1]
    res = ""
    for i in range(0,len(s)):
        res += P[(P.find(s[i])+k)%28]
    print(res[::-1])