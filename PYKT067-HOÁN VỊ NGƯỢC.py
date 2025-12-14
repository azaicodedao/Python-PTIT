t = int(input())
def HV(i,vs,n,tmp):
    for j in range(1,n+1):
        if vs[j] == 0:
            tmp.append(str(j))
            vs[j] = 1
            if i == n:
                a.append(''.join(tmp))
            else:
                HV(i+1,vs,n,tmp)
            vs[j] = 0
            tmp.pop()
a = []
for _ in range(t):
    n = int(input())
    a = []
    vs = [0]*(n+1)
    tmp = []
    HV(1,vs,n,tmp)
    print(len(a))
    print(*a[::-1])