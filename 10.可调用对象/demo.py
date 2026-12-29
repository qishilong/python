class Adder:
    def __init__(self, value):
        self.value = value

    def __call__(self, value):
        return self.value + value

adder = Adder(1)
print(adder(2))
print(adder(3))