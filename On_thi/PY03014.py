t = int(input())
for _ in range(t):
    a = input()
    ans = []
    i = 1
    for x in a:
        if x == "(":
            print(i, end=" ")
            ans.append(i)
            i += 1
        if x == ")":
            print(ans.pop(), end=" ")
    while len(ans) > 0:
        print(ans.pop(), end=" ")
    print()
