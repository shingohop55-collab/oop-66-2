from abc import ABC, abstractmethod


class Hero(ABC):
    def __init__(self, name, level, health, strength):
        self.name = name
        self.level = level
        self.__health = health
        self.strength = strength

    def greet(self):
        print(f"Привет, я {self.name}, мой уровень {self.level}")

    def rest(self):
        print(f"{self.name} отдыхает")
        self.__health += 1

    @abstractmethod
    def attack(self):
        pass


class Warrior(Hero):
    def attack(self):
        print(f"Воин {self.name} атакует мечом")


class Mage(Hero):
    def attack(self):
        print(f"Маг {self.name} использует магию")


class Assassin(Hero):
    def attack(self):
        print(f"Ассасин {self.name} атакует из-под тишка")


warrior = Warrior("Connan", 10, 200, 80)
mage = Mage("Merlin", 15, 120, 40)
assassin = Assassin("Shadow", 12, 150, 60)

warrior.greet()
warrior.attack()
warrior.rest()

mage.greet()
mage.attack()
mage.rest()

assassin.greet()
assassin.attack()
assassin.rest()