s = input()
while len(s) > 1:
    mid = len(s) // 2
    s = str(int(s[:mid]) + int(s[mid:]))
    print(s)
