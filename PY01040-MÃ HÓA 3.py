def rotate(s):
    x = sum((ord(i)-ord('A'))for i in s)
    x%=26
    s = ''.join(chr((ord(i)-ord('A')+x)%26+ord('A')) for i in s)
    return s
t = int(input())
for _ in range(t):
    s = input()
    x = len(s)//2
    s1 = s[:x]
    s2 = s[x:]
    s1 = rotate(s1)
    s2 = rotate(s2)
    s1 = ''.join(chr((ord(s1[i]) - ord('A') + ord(s2[i]) - ord('A')) % 26 + ord('A')) for i in range(x))
    print(s1)
