t = int(input())
while t :
    t-=1
    n = input()
    mul = 1
    for i in n:
        if int(i) != 0 : mul *= int(i)
    print(mul)