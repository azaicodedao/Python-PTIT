t = int(input())
while t:
    t-=1
    n, d = map(int,(input()).split())
    list1 = list(map(int,input().split()))
    list2 = list1[0:d]
    list1.extend(list2)
    list1 = list1[d:]
    for i in list1:
        print(i, end=" ")
    print()