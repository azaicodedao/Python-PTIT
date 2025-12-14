t = int(input())
Student = {}
for _ in range(t):
    Student.update({input() : list(map(int,input().split()))})
    a = sorted(Student,key = lambda x: (- Student[x][0],Student[x][1],x))
for x in a:
    print(x,Student[x][0],Student[x][1])