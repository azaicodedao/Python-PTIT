
b = set()
while True:
    try:
        s=input()
        if s =='':continue        
        for i in s.split():
             b.add(int(i)%42)
            
    except:
        break
print(len(b))