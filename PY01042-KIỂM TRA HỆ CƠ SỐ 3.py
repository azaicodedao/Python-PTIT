t = int(input())
def check(s):
    for i in s:
        if i !='0' and i != '1' and i!='2': return False
    return True
while t:
    t-=1
    if check(input()): print("YES")
    else : print("NO")