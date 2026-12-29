from typing import Any

# 编写一个元类 LogMeta，自动为类中每个非私有方法（即不以 _ 开头的方法）添加执行日志。调用方法时，先打印 [LOG] 调用 {方法名}，再执行原方法：
class LogMeta(type):
    def __new__(mcs, name: str, bases: tuple[type, ...], namespace: dict[str, Any]):
        # key: str
        for key, value in namespace.items():
            if not key.startswith('_') and callable(value):
                namespace[key] = mcs.log_wrapper(value)
        return super().__new__(mcs, name, bases, namespace)

    @staticmethod
    def log_wrapper(func):
        def wrapper(*args, **kwds):
            print(f'[Log] 开始调用 {func.__name__}')
            result = func(*args, **kwds)
            print(f'[Log] {func.__name__} 调用结束')
            return result

        return wrapper

class Calculator(metaclass=LogMeta):
    def add(self, a, b):
        return a + b
    
    def sub(self, a, b):
        return a - b

calc = Calculator()
print(calc.add(3, 5))
print(calc.sub(10, 4))

# 应该输出：
# [LOG] 调用 add
# 8
# [LOG] 调用 sub
# 6