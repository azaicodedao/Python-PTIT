t = int(input())
while t:
    t-=1
    s = input()
    x = 'a'
    ans=''
    for i in s:
        if i.isalpha():
            x = i
        else:
            ans += x * int(i) 
    print(ans)
