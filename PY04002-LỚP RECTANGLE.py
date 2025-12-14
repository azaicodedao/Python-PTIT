
class Rectangle :
    def __init__(self, x, y, color) :
        self.x = x
        self.y = y
        self.color = color.lower().capitalize()
    def perimeter(self):
        return (self.x+self.y)*2

    def area(self):
        return self.x * self.y
    
    def Color(self):
        return self.color
    
    def output(self):
        if self.x <= 0 or self.y <= 0: print("INVALID")
        else:
            print(self.perimeter(),self.area(), self.color)

a = input().split()
rec = Rectangle(int(a[0]), int(a[1]), (a[2]))
rec.output()
