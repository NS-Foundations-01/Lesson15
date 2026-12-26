

class Talaba():
    unversitet = 'SAMDU'

    
    def __init__(self, name, age):
        self.name = name
        self.age = age


    @classmethod
    def unver(cls):
        print(cls.unversitet)

    def inter(self):
        return int(self.age)


talaba1 = Talaba('Ali', '23')

print(talaba1.__dict__)









