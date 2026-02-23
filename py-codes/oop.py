# 1: Define a Rectangle class
class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height
    
    def getArea(self):
        return self.width * self.height
    
    def getPerimeter(self):
        return 2 * (self.width + self.height)
    
    def setWidth(self, width):  # Exercise 3
        self.width = width


# 2: three Rectangle objects and print their areas
r1 = Rectangle(4, 5)
r2 = Rectangle(7, 3)
r3 = Rectangle(10, 2)

print("Areas:")
print(f"Rectangle 1: {r1.getArea()}")   
print(f"Rectangle 2: {r2.getArea()}")   
print(f"Rectangle 3: {r3.getArea()}")   


# 3: Test setWidth
print("\nBefore setWidth:", r1.width)
r1.setWidth(15)
print("After setWidth:", r1.width)
print("New Area:", r1.getArea())         


#4: what happens if you forget self before a data field in __init__
class BrokenRectangle:
    def __init__(self, width, height):
        width = width    
        self.height = height
    
    def getArea(self):
        return self.width * self.height  

br = BrokenRectangle(4, 5)
try:
    print(br.getArea())
except AttributeError as e:
    print(f"\nExercise 4 Error: {e}")
    print("Forgetting 'self.' means the variable is local to __init__ only.")
    print("It is NOT stored on the object, so accessing it later raises AttributeError.")