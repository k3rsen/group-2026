import math
class Shape:
    def area(self):
        raise NotImplementedError
class Circle(Shape):
    def __init__(self, radius):
        if radius <= 0:
            raise ValueError("Радиус должен быть положительным")
        self.radius = radius
    def area(self):
        return math.pi * self.radius ** 2
class Rectangle(Shape):
    def __init__(self, width, height):
        if width <= 0 or height <= 0:
            raise ValueError("Стороны должны быть положительными")
        self.width = width
        self.height = height
    def area(self):
        return self.width * self.height
def total_area(shapes):
    return sum((shape.area() for shape in shapes), 0.0)