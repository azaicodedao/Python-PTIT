import sys

ans = []
s = list(sys.stdin.read().lower().split())
ind = 0
for i in range(len(s)):
    if s[i][-1] == "." or s[i][-1] == "?" or s[i][-1] == "!":
        s[ind] = s[ind].capitalize()
        s[i] = s[i][:-1]
        ans.append(" ".join(s[ind : i + 1]))
        ind = i + 1
for x in ans:
    print(x)
