class Hero:
    def __init__(self, name, level, health, strength):
        self.name = name
        self.level = level
        self.health = health
        self.strength = strength

    def greet(self):
        print(f"Привет! Я {self.name}, уровень {self.level}!")

    def attack(self):
        print(f"{self.name} наносит удар! Сила: {self.strength}")

    def rest(self):
        self.health += 20
        print(f"{self.name} отдыхает... Здоровье восстановлено: {self.health}")


class Warrior(Hero):
    def __init__(self, name, level, health, strength, stamina):
        super().__init__(name, level, health, strength)
        self.stamina = stamina

    def attack(self):
        print(f"Воин {self.name} атакует мечом! Выносливость: {self.stamina}")


class Mage(Hero):
    def __init__(self, name, level, health, strength, mana):
        super().__init__(name, level, health, strength)
        self.mana = mana

    def attack(self):
        print(f"Маг {self.name} кастует заклинание! Мана: {self.mana}")


class Assassin(Hero):
    def __init__(self, name, level, health, strength, stealth):
        super().__init__(name, level, health, strength)
        self.stealth = stealth

    def attack(self):
        print(f"Ассасин {self.name} атакует из-под тишка! Скрытность: {self.stealth}")


warrior = Warrior("Connan", 10, 200, 80, 100)
mage = Mage("Merlin", 15, 120, 40, 300)
assassin = Assassin("Shadow", 12, 150, 60, 95)

warrior.greet()
warrior.attack()
warrior.rest()

mage.greet()
mage.attack()
mage.rest()

assassin.greet()
assassin.attack()
assassin.rest()

print("\n=== Полиморфизм ===")
heroes = [warrior, mage, assassin]
for hero in heroes:
    hero.attack()