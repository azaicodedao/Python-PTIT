t = int(input())
def check(s):
    if len(s) % 2 == 0: return False
    if len(s) > 2: 
        if s[0] == s[1]: return False
        for i in range (2,len(s),2):
            if s[i] != s[0]: return False
    return True
while t:
    t-=1
    s = input()
    if check(s): print("YES")
    else : print("NO")