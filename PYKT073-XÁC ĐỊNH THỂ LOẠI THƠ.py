n = int(input())
poem = []
line = []
ok1 = 0
ok2 = 0
i = 0
for _ in range(n):
    line.append(input())
while i < n:
    if i + 3 < n and all(len(line[i + j].split()) == 7 for j in range(4)):
        poem.append(2)
        i += 4
    elif len(line[i].split()) == 6 and len(line[i + 1].split()) == 8:
        poem.append(1)
        while i + 1 < n and len(line[i].split()) == 6 and len(line[i + 1].split()) == 8:
            i += 2
    else:
        i += 1
print(len(poem))
for x in poem:
    print(x)
