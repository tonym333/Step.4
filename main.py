class Human:
    def __init__(self, name, energy):
        self.name = name
        self.energy = energy

    def eat(self, food):
        self.energy += food.nutrition
        return f"{self.name} ate {food.name} and gained {food.nutrition} energy."

    def status(self):
        return f"{self.name} has {self.energy} energy."

class Food:
    def __init__(self, name, nutrition):
        self.name = name
        self.nutrition = nutrition

# Example simulation
apple = Food("Apple", 5)
bread = Food("Bread", 10)

human1 = Human("Alice", 20)

print(human1.status())
print(human1.eat(apple))
print(human1.status())
print(human1.eat(bread))
print(human1.status())
