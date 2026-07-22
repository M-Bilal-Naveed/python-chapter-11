#super()
#super is used to call the parent constructor
#it will be call in which constructor that we want to call its parent one

class Parent:
    company = "ITC"
    name = "bilal"

    def __init__(self):
        print('Constructor of Parent')

    def show(self):
        print(f"The name is {self.name} and the company is {self.company}")

class Parent2(Parent):
    language = "Python"

    def __init__(self):
        super().__init__()
        print('Constructor of Parent2')

    def showLanguage(self):
        print(f"The language is {self.language}")

class Coder(Parent2):
    company = "ITC Info"

    def __init__(self):
        super().__init__()
        print('Constructor of Coder')

    def showDetail(self):
        print(f"The name is {self.name} and the language is {self.language}")

a = Coder()
a.show()
a.showLanguage()
a.showDetail()