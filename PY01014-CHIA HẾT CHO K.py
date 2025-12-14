a,k,n = map(int, input().split())
ok =0
for i in range (1, int(n/k)+1):
        h = k *i
        if h-a > 0:    
            print(h-a,end=" ")
            ok = 1
if ok == 0: print(-1)
