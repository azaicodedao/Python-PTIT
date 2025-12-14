from math import*
t = int(input())
while t:
    t-=1
    x = int(input())
    a = x
    print("1 * ",end="")
    for i in range(2,int(sqrt(a))+ 1):
        cnt = 0
        if x % i == 0:  
            while x % i == 0:
                cnt+=1
                x//= i
            if cnt > 0: print(str(i)+"^"+str(cnt)+" ",end="")
            if x > 1 : print("* ",end="")
    if x > 1 : print(str(x)+"^"+str(1),end="")
    print("\n")    
    