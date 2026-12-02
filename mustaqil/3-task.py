class Shape:
    def __init__(self,length=5,symbol = "*"):
        self.setLength(length)
        self.setSymbol(symbol)

    def setSymbol(self,symbol):
        if len(symbol) > 1 or symbol == "":
            self.symbol = "*"
        else:
            self.symbol = symbol

    def setLength(self, length):
        if  length <= 0:
            self.length = 5
        else:
            self.length = length

    def show(self):
        pass

class Line(Shape):
    def show(self):
        print(self.symbol * self.length)

class Triangle(Shape):
    def show(self):
        for n in range(1, self.length + 1):
            print(self.symbol * n)

class Rectangle(Shape):
    def show(self):
        for i in range(self.length):
            print(self.symbol * self.length)

class NullShape(Shape):
    def show(self):
        print("Bosh shakl")


print("Line: ")
L=Line(5)
L.show()

print("Triangle:")
T=Triangle(5)
T.setLength(5)

T.show()
print("Rectangle:")
R=Rectangle(4)
R.setLength(6)
R.show()

print("Bosh shakl: ")
S=NullShape()
S.show()

