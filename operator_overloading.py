# operators can be overload in python by using the dunder methods
#methods are 
# __mul__, __add__, __sub__, __truediv__, __floordiv__, __str__, __len__

class Number:
    def __init__(self, n):
        self.n = n

    def __add__(self, num):
        return self.n + num.n
    
    def __sub__(self, num):
        return self.n - num.n
    
    def __mul__(self, num):
        return self.n * num.n
    
    def __truediv__(self, num):
        return self.n / num.n
    
    def __floordiv__(self, num):
        return self.n // num.n
    
    def __str__(self):
        return str(self.n)
    
    def __len__(self):
        return self.n

n = Number(1)
m = Number(2)
print(n+m)
print(n-m)
print(n*m)
print(n/m)
print(n//m)
print(n)
print(str(n))