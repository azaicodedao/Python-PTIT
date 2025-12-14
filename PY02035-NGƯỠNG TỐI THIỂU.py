s = input()
k = int(input())
ans = []
set_ans = []
ok = 1
for i in range(0, len(s) - 1, 2):
    if int(s[i : i + 2]) not in ans:
        set_ans.append(int(s[i : i + 2]))
    ans.append(int(s[i : i + 2]))
for i in sorted(set_ans):
    if ans.count(i) >= k:
        print(i, ans.count(i))
        ok = 0
if ok:
    print("NOT FOUND")
