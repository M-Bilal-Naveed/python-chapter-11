class Complex:
    def __init__(self, r, i):
        self.r = r
        self.i = i

    def __add__(self, c):
        return Complex(self.r + c.r, self.i+ c.i)
        
    def __mul__(self, c):
        real_part =  self.r * c.r - self.i * c.i
        img_part =  self.r * c.r - self.i * c.i
        return Complex(real_part, img_part)

    def __str__(self):
        return f"{self.r} + {self.i}i"
        

a = Complex(1,2)
b = Complex(3,4)
print(a + b)
print(a * b)