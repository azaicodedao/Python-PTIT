def Tong(n):
    sum = 0 
    for i in n:
        sum += ord(i) - ord('0')
    return str(sum)
n = input()
if n[0] =='-': n = n[1:]
cnt = 0
while len(n) > 1:
    cnt+=1
    n = Tong(n)
print(cnt)
# De quy qua sau co the WA 
# khong xu li so am