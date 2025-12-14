t = int(input())
while t:
    t-=1
    arr = [int(x) for x in input()] #/list comprehension
    for i in range(len(arr)-1,0,-1):
        if arr[i] >=5:
            arr[i-1] += 1
        arr[i] = 0
    if arr[0] == 10:
        arr[0] = 0
        arr = [1] + arr
    for i in arr:
        print(i,end='')
    print()

