# 正整数（带默认值回退）
# `__new__` 可以返回不同类型的对象。当返回的对象不是当前类的实例时，`__init__` 不会被执行
class PositiveInt:
    _value = 0

    def __new__(cls, value):
        print("PositiveInt.__new__ 被调用")
        if value < 0:
            # cls._value = 0
            return 0
        return super().__new__(cls)

    def __init__(self, value):
        print("PositiveInt.__init__ 被调用")
        self.value = value


position = PositiveInt(6)
print(type(position))
print(position.value)

position1 = PositiveInt(-1)
print(type(position1))
print(position1)
