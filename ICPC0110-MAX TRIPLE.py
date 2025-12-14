# t = int(input())
# a = -2**63
# while t:
#     t-=1
#     n = int(input())
#     list1 = list(map(int,input().split()))
#     first = second = third = a # first lon nhat
#     for i in list1:
#         if i > first:
#             third = second
#             second = first
#             first = i
#         elif i > second:
#             third = second
#             second = i
#         elif i > third:
#             third = i
#     print(first+second+third)


def solve(n,a):
    if n<3:
        return 0
    a.sort()
    return a[-1]+a[-2]+a[-3]
t=int(input())
for _ in range(t):
    n=int(input())
    a=list(map(int,input().split()))
    print(solve(n,a))
