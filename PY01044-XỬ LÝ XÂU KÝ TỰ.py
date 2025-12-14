s1 = input().lower().split()
s2 = input().lower().split()
set1 = set(s1)
set2 = set(s2)
list1 = sorted(set1|set2)
list2 = sorted(set1 & set2)
for i in list1:
    print(i,end=" ")
print()
for i in list2:
    print(i,end=" ")