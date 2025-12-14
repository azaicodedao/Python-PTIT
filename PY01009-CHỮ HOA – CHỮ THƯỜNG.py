s = input()
low = 0
up = 0
for i in s:
    if i >= 'a' and i <= 'z':
        low += 1
    elif i >= 'A' and i <= 'Z': up += 1
if low >= up:
    print(s.lower())
else:
    print(s.upper())
