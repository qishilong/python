# 复用已有对象，避免重复创建
class ConnectPool:
    _pool = {}

    def __new__(cls, conn_key):
        if conn_key not in cls._pool:
            cls._pool[conn_key] = super().__new__(cls)
        return cls._pool[conn_key]


pool1 = ConnectPool('conn_key1')
pool2 = ConnectPool("conn_key2")
pool3 = ConnectPool("conn_key1")
pool4 = ConnectPool('conn_key3')

print(f'{pool1 is pool2}, {pool1 is pool3}, {pool2 is pool4}')
