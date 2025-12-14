n = int(input())
st = []
arr = list(map(int,input().split()))
for x in arr:
    if len(st) != 0 and (st[-1] + x) % 2 == 0:
        st.pop()
    else: st.append(x)
print(len(st))
