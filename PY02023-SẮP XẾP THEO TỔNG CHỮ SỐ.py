t = int(input())
def Sum(n):
    sum_x= 0
    for i in n : sum_x+=int(i)
    return sum_x
while t:
    t-=1
    n = int(input())
    a = list(map(int,input().split()))
    a=sorted(a,key = lambda x : (Sum(str(x)),x))
    for i in a : print(i,end=" ")
    print()