t = int(input())
for _ in range(t):
    s1, s2 = input().split()
    s = ""
    for x in s1:
        if "a" <= x <= "z":
            s += chr((ord(x) - ord("a") + int(s2)) % 26 + ord("a"))
        else:
            s += chr((ord(x) - ord("A") + int(s2)) % 26 + ord("A"))
    print(s)
