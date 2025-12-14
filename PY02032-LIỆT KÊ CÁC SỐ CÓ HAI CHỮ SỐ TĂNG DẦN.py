s = input()
ans = []
for i in range(0, len(s) - 1, 2):
    if int(s[i : i + 2]) not in ans:
        ans.append(int(s[i : i + 2]))
print(*sorted(ans))
