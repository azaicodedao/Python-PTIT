# f = [0]*15
# n = input()
# def HV(i,s):
#     for j in range (0,len(n)):
#         if f[j] == 0:
#             s+=n[j]
#             f[j]=1
#             if i == len(n)-1:
#                 print(s)

#             else :
#                 HV(i+1,s)
#             f[j] = 0
#             s = s[:-1]
# HV(0,"")
s = input()
vs = [0] * len(s)
ans = []


def HV(i):
    for j in range(len(s)):
        if vs[j] == 0:
            ans.append(s[j])
            vs[j] = 1
            if i == len(s) - 1:
                print("".join(ans))
            else:
                HV(i + 1)
            ans.pop()
            vs[j] = 0


HV(0)
