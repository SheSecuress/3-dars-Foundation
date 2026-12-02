class Product:
    def __init__(self, name:str,price:float):
        self.name = name 
        self.amount = price

    def __add__(self, other):
        return  self.amount + other.amount

    def __sub__(self, other):
        return self.amount - other.amount

    def __mul__(self, other):
        return  self.amount * other

    def  __truediv__(self, other):
        return  self.amount / other.amount
           
    def __str__(self):
        return f"{self.name}: {self.amount}"

p1 = Product("Olma", 3000)
p2 = Product("Banan", 5000)
p = p1 + p2
print(p)   # 8000
print(p2 - p1)   # 2000
print(p1 * 3)    # 9000
print(p2 / p1)   # 1.66...

