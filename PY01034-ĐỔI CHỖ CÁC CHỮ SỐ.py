# Bai nay dung sinh HV trc do
t = int(input())
for _ in range(t):
    a = input()
    s = list(a)
    x = len(a) - 2
    while s[x] <= s[x + 1] and x > -1:
        x -= 1

    if x == -1:
        print(-1)
    else:
        # Tim phan tu nho hon s[x] lon nhat
        k = 0
        best = "-1"
        for ind in range(x + 1, len(s)):
            if s[ind] < s[x] and s[ind] > best:
                best = s[ind]
                k = ind
        # swap
        s[x], s[k] = s[k], s[x]
        if s[0] == "0":
            print(-1)
        else:
            print("".join(s))
