# Single inheritance 
# make a derived class from a base class

class Employee:
    company = "ITC"
    def show(self):
        print(f"The name is {self.name} and the salary is {self.salary}")

class Programmer(Employee):
    company = "ITC Info"

    def showLanguage(self):
        print(f"The name is {self.name} and the language is {self.language}")

a = Employee()
b =Programmer()
print(a.company, b.company)

# Multiple inheritance 
# make a derived class from two or more base classes

class Parent:
    company = "ITC"
    name = "bilal"
    def show(self):
        print(f"The name is {self.name} and the company is {self.company}")

class Parent2:
    language = "Python"
    def showLanguage(self):
        print(f"The language is {self.language}")

class Coder(Parent, Parent2):
    company = "ITC Info"

    def showDetail(self):
        print(f"The name is {self.name} and the language is {self.language}")

a = Coder()
a.show()
a.showLanguage()
a.showDetail()