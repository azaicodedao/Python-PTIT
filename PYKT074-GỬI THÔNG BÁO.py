t = int(input())
for _ in range(t):
    s = input().split()
    ans = s[0]
    for x in s[1:]:
        if len(ans) + 1 + len(x) < 100:
            ans += " " + x
        else:
            break
    print(ans)
