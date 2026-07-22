# Multilevel inheritance 
# make a derived class from a base classes and make another derived class from this derived class

class Parent:
    company = "ITC"
    name = "bilal"
    def show(self):
        print(f"The name is {self.name} and the company is {self.company}")

class Parent2(Parent):
    language = "Python"
    def showLanguage(self):
        print(f"The language is {self.language}")

class Coder(Parent2):
    company = "ITC Info"

    def showDetail(self):
        print(f"The name is {self.name} and the language is {self.language}")

a = Coder()
a.show()
a.showLanguage()
a.showDetail()