t = int(input())
for _ in range(t):
    s = input()
    ans = ""
    d = 0
    for i in s:
        if i.isalpha():
            ans += i
        else:
            d += int(i)
    print("".join(sorted(ans)), d, sep="")
