t = int(input())
while t:
    t-=1
    n = int(input())
    s = input()
    x = 1
    if n == 4: x =2
    if n == 8: x = 3
    if n == 16: x =4
    s1 = ""
    while len(s) % x != 0:
        s = '0'+s
    for i in range(0,len(s),x):
        num = int(s[i:i+x],2)
        if num < 10 :
            s1+=str(num)
        else:
            s1+=chr(ord('A')+num-10)
            
    print(s1)