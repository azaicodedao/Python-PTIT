t = int(input())
def isLucky(s):
    for i in s:
        if i != '4' and i != '7':
            return False
    return True

while t:
    t-=1
    s = input()
    if isLucky(s):
        print("YES")
    else: print("NO")
