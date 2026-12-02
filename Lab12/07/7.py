class Point:
    def __init__(self, x, y):
        self.x = x
        self.y =y
    def __str__(self):
        return '(' + str(self.x) + '; ' + str(self.y) + ')'

class Rectangle:
    def __init__(self, tl, rd):
        self.topleft = tl
        self.rightdown = rd
    def __str__(self):
        return '|' + str(self.topleft) + '-' + str(self.rightdown) + '|'

x = Rectangle(Point(0, 0), Point(10, 8))
print (x)