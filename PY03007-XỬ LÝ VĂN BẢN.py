import sys
a = list(sys.stdin.read().lower().split())
van_ban = {}
index = 0
cnt = 0
for i in range(len(a)):
    if a[i][-1]=='.' or a[i][-1]=='!' or a[i][-1]=='?':
        van_ban[cnt]=a[index:i]
        van_ban[cnt].append(a[i][:-1])
        van_ban[cnt][0] = van_ban[cnt][0].capitalize()
        index = i+1
        cnt+=1
for x,y in van_ban.items():
    print(" ".join(y))
