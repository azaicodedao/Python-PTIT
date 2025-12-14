t = int(input())
def check(s):
    for i in range(2,len(s),2):
        if s[i] != s[i-2]:
            return False
    for i in range(3,len(s),2):
        if s[i] != s[i-2]:
            return False   
    return True
while t:
    t-=1
    n = input()
    if check(n) :
        print("YES")
    else : print("NO")