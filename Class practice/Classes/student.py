import Person

class student(Person):
    def __init__(self, fname, lname, year):
        super().__init__(fname, lname)
        self.graduationyear =  2019
        
x = student("Sbusiso", "Dladla", 2019)
print(x)