# 对象的创建过程
def create_object(cls, *args, **kwargs):
    obj = cls.__new__(cls, *args, **kwargs)

    if isinstance(obj, cls):
        obj.__init__(*args, **kwargs)

    return obj


class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def sayHi(self):
        print(f"my name is {self.name}, I'm {self.age} years old")


p = create_object(Person, 'obj', 5)
p.sayHi()
