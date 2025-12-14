# 100000 chu so - > ep int() bi sai
# dung len -> so am IR
a = input()
cnt = 0
while len(a) > 1:
    cnt += 1
    sum_a = sum((ord(i) - ord("0")) for i in a)
    a = str(sum_a)
print(cnt)
