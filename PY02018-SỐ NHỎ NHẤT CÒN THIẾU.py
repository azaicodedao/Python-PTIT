t = int(input())
b = [0]*3000001
tmp = 0
a = list(map(int,input().split()))
for i in a:
    b[i]+=1
    tmp = max(tmp,i)
ok = 0
for i in range (1,tmp+1):
    if b[i]==0:
        print(i)
        ok = 1
        break
if ok == 0 : print(tmp+1)