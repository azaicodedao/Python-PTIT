s = input()
c4 = 0
c7 = 0
for i in s:
    if i == '4': c4+=1
    if i =='7': c7 +=1
if c4 + c7 == 4 or c4 + c7 == 7:
    print("YES")
else: print("NO")
