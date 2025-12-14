n = int(input())
list1 = list(map(int,input().split()))
cnt = 0
for i in range (0,n):
    for j in range (i+1,n):
        if list1[i] > list1[j]:
            cnt+=1
print(cnt)