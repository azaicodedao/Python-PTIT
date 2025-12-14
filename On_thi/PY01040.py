def rotate(s):
    a = sum((ord(i) - ord("A")) for i in s)
    res = "".join(chr((ord(i) - ord("A") + a) % 26 + ord("A")) for i in s)
    return res


t = int(input())
for _ in range(t):
    s = input()
    x = len(s) // 2
    s1, s2 = rotate(s[:x]), rotate(s[x:])
    e = sum((ord(i) - ord("A")) for i in s2)
    s1 = "".join(
        chr((ord(s1[i]) - 2 * ord("A") + ord(s2[i])) % 26 + ord("A")) for i in range(x)
    )
    print(s1)
