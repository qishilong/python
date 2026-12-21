# 单例模式
class Database:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance


database = Database()
database1 = Database()


print(database is database1)
