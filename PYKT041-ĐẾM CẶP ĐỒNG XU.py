n = int(input())
row = [0] * n
col = [0] * n
for i in range(n):
    s = input()
    for j in range(n):
        if s[j] == "C":
            row[i] += 1
            col[j] += 1
cnt = 0
for i in range(n):
    if row[i] > 1:
        cnt += row[i] * (row[i] - 1) // 2
    if col[i] > 1:
        cnt += col[i] * (col[i] - 1) // 2
print(cnt)
