#Class Method
#A class method is a method which is bound to the class and not to object of the class.
# @classmethod decorator is used to create a class method
# Is a way to direct access to the class value not the object value that we are passed

class A:
    a = 1

    @classmethod
    def show(cls):
        print(f"The class value of a is {cls.a}")

e = A()
e.a =45
e.show()