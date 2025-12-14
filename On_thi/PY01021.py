t = int(input())
for _ in range(t):
    a = input()
    ans = []
    cns = 0
    for i in a:
        if i.isdigit():
            cns += int(i)
        else:
            ans.append(i)
    ans.sort()
    ans.append(str(cns))
    print("".join(ans))
