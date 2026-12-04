# Object Creation --> Constructor

# MAGIC METHODS --> __init__, __str__, __float__

class Student:
    def __init__(self,name,age):        #self --> variable
        # __init__ --> assign a value to a object
        self.name=name
        self.age=age
s1=Student("abc",18)
s2=Student("xyz",19)
print(s1.name,s1.age,s1)
print(s2.name,s2.age,s2)
print(type(s1.age),float(s1.age))
print(str(s1))


class Student:
    def __init__(self,name,age):        #self --> variable
        # __init__ --> assign/update a value to a object
        self.name=name
        self.age=age
    def __str__(self):
        # modify the object into string
        return f"Student({self.name},{self.age})"
    
s1=Student("abc",18)
s2=Student("xyz",19)
print(s1,type(s1))
