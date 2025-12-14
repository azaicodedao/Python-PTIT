s = input()
while len(s) % 3 != 0:
    s = "0"+s
ans=""
for i in range(0,len(s),3):
    ans+= str(int(s[i:i+3], 2))
print(ans)