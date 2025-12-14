t = int(input())
st = {}
for _ in range(t):
    st.update({input(): [int(i) for i in input().split()]})
st = sorted(st.items(), key=lambda x: (-x[1][0], x[1][1], x[0]))
for x in st:
    print(x[0], x[1][0], x[1][1])
