s = input()
ans = []
set_ans = []
for i in range(0, len(s) - 1, 2):
    if int(s[i : i + 2]) not in ans:
        set_ans.append(int(s[i : i + 2]))
    ans.append(int(s[i : i + 2]))
for i in set_ans:
    print(i, ans.count(i))
