# 实现一个计数器类
# 初始化时指定起始值
# 每次调用实例，计数器值加 1
# 支持 reset() 方法重置为初始值
# 支持 get() 方法获取当前值

class Counter():

    def __init__(self, start):
        self.start = start
        self.value = start

    def __call__(self, value = 1):
        self.value += value
        return self.value

    def get(self):
        return self.value
    
    def reset(self):
        self.value = self.start

c = Counter(10)
print(c())      # 11
c()             # 12
print(c.get())  # 12
c.reset()
print(c.get())  # 10