n = int(input())
a = []
for i in range(n):
    s = input().strip()+'a'
    tmp = ''
    for i in s:
        if i.isdigit():
            tmp += i
        elif tmp !='':
            a.append(int(tmp))
            tmp = ''
a.sort()
for x in a:
    print(x)
