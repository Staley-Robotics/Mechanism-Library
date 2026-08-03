num_animals = 0
class Animal:
    def __init__(self, species, age):
        global num_animals
        self.species = species
        self.age = age
        num_animals += 1  # This line is incorrect because it does not reference the class variable correctly

    @classmethod
    def inc_num_animals(cls):
        cls.num_animals += 1
a1 = Animal("sdf", 2)
a2 = Animal("cat", 3)

print(num_animals)  # This will print 0, because num_animals is not being incremented correctly