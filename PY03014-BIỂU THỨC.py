t = int(input())
for _ in range(t):
    s = input()
    st = []
    i = 1
    for x in s:
        if x == "(":
            print(i, end=" ")
            st.append(i)
            i += 1
        elif x == ")":
            print(st.pop(), end=" ")
    while len(st) > 0:
        print(st.pop(), end=" ")
    print()
