# Inheritance
# A way to create a new class from the existing ones

# This is the base class or parent class
class Employee:
    company = "ITC"
    def show(self):
        print(f"The name is {self.name} and the salary is {self.salary}")

# class Programmer:
#     company = "ITC Info"
#     def show(self):
#         print(f"The name is {self.name} and the salary is {self.salary}")

#     def showLanguage(self):
#         print(f"The name is {self.name} and the language is {self.language}")

# This is an inheritance class or child class
class Programmer(Employee):
    company = "ITC Info"

    def showLanguage(self):
        print(f"The name is {self.name} and the language is {self.language}")

a = Employee()
b =Programmer()
print(a.company, b.company)