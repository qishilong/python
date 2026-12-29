# 编写一个元类 SingletonMeta，使得任何使用该元类的类都自动成为单例模式：
class SingletonMeta(type):
    _instance = {}
    def __call__(cls, *args, **kwds):
        if(cls not in cls._instance):
            int = super().__call__(*args, **kwds)
            cls._instance[cls] = int
        return cls._instance[cls]

class Database(metaclass=SingletonMeta):
    def __init__(self, host):
        self.host = host

db1 = Database("localhost")
db2 = Database("remote")
print(db1 is db2)  # 应该输出 True
print(db1.host)    # 应该输出 localhost


# class SingletonMeta(type):
#     _instances = {}

#     def __new__(mcs, name, bases, namespace):
#         cls = super().__new__(mcs, name, bases, namespace)

#         orig_new = cls.__new__
#         orig_init = cls.__init__
#         initialized = set()

#         def singleton_new(target_cls, *args, **kwargs):
#             if target_cls not in SingletonMeta._instances:
#                 if orig_new is object.__new__:
#                     instance = orig_new(target_cls)
#                 else:
#                     instance = orig_new(target_cls, *args, **kwargs)
#                 SingletonMeta._instances[target_cls] = instance
#             return SingletonMeta._instances[target_cls]

#         def singleton_init(self, *args, **kwargs):
#             target_cls = type(self)
#             if target_cls in initialized:
#                 return
#             orig_init(self, *args, **kwargs)
#             initialized.add(target_cls)

#         cls.__new__ = staticmethod(singleton_new)
#         cls.__init__ = singleton_init
#         return cls


# class Database(metaclass=SingletonMeta):
#     def __init__(self, host):
#         print(f"Database.__init__ called with host={host}")
#         self.host = host


# db1 = Database("localhost")
# db2 = Database("remote")
# print(db1 is db2)  # True
# print(db1.host)    # localhost