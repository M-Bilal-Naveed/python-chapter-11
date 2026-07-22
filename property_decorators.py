# Property Decorators
#It converts a method into a read-only property.

class A:
    a = 1

    @classmethod
    def show(cls):
        print(f"The class value of a is {cls.a}")

    @property
    def name(self):
        return f'{self.fname} {self.lname}'
    
    @name.setter
    def name(self, value):
        self.fname = value.split(" ")[0]
        self.lname = value.split(" ")[1]

e = A()
e.a =45
e.show()

e.name = "Bilal Naveed"
print(e.fname, e.lname)