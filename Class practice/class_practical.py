class MyClass:
    def __init__(self, name, age = 18): 
        self.name = name
        self.age = age
    
p1 = MyClass("Sbusiso")
p2 = MyClass("Neo", 20)

print(p1.name, p1.age)
print(p2.name, p2.age)
