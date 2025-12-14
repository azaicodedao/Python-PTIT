t = int(input())
while t:
    t-=1
    m,n = map(str,input().split())
    string = input().split()
    if(len(string) > 1):
        x, s = string[0], string[1]
    else:
        x = string[0]
        s = input()
    s1 = s.replace(m,n)
    s2 = s.replace(n,m)
    x1 = x.replace(m,n)
    x2 = x.replace(n,m)
    sum1 = int(s)+int(x)
    sum2 = int(x1)+int(s1)
    sum3 = int(x2)+int(s2)
    sum_max = max(sum1,max(sum2,sum3))
    sum_min = min(sum1,min(sum2,sum3))
    print(sum_min,sum_max)