t  = int(input())
zodiac = [
    (21,3,19,4,"Bach Duong"), #cactuple
    (20,4,20,5,"Kim Nguu"),
    (21,5,20,6,"Song Tu"),
    (21,6,22,7,"Cu Giai"),
    (23,7,22,8,"Su Tu"),
    (23,8,22,9,"Xu Nu"),
    (23,9,22,10,"Thien Binh"),
    (23,10,22,11,"Thien Yet"),
    (23,11,21,12,"Nhan Ma"),
    (22,12,19,1,"Ma Ket"),
    (20,1,18,2,"Bao Binh"),
    (19,2,20,3,"Song Ngu"),
]
while t:
    t-=1
    d, m = map(int,input().split())
    for x in zodiac:
        if (d>=x[0] and m==x[1]) or (d<=x[2] and m==x[3]): 
            print(x[4])