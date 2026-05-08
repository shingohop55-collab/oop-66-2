# from abc import ABC, abstractmethod
#
# class Equipment(ABC):
#     @abstractmethod
#     def use(self):
#         pass
#
# # Три вида оборудования
# class Gun(Equipment):
#     def use(self):
#         print("Стреляет из пушки — БАМ!")
#
# class Shield(Equipment):
#     def use(self):
#         print("Активирует щит — защита 100%!")
#
# class Scanner(Equipment):
#     def use(self):
#         print("Сканирует территорию — враги обнаружены!")
#
#
#
# class Weapon:
#     def __init__(self, name, damage):
#         self.name = name
#         self.damage = damage
#
#
# class Transformer:
#     def __init__(self, name, health, strength, weapon):
#         self.name = name
#         self.__health = health
#         self.__strength = strength
#         self.weapon = weapon  # объект внутри объекта!
#
#     def get_health(self):
#         return self.__health
#
#     def set_health(self, value):
#         if value < 0:
#             self.__health = 0
#             print(f"{self.name} мёртв!")
#         elif value > 100:
#             self.__health = 100
#             print(f"Максимальное здоровье — 100!")
#         else:
#             self.__health = value
#
#     def get_strength(self):
#         return self.__strength
#
#     def set_strength(self, value):
#         if value < 0:
#             self.__strength = 0
#             print(f"{self.name} потерял всю силу!")
#         elif value > 200:
#             self.__strength = 200
#             print(f"Максимальная сила - 200!")
#         else:
#             self.__strength = value
#
#
#     def info(self):
#         print(f"Имя: {self.name}, Здоровье: {self.__health}, Сила: {self.__strength}")
#
#     def attack(self):
#         print(f"{self.name} атакует оружием '{self.weapon.name}' — урон: {self.weapon.damage}")
#
# class Autobot(Transformer):
#     def transform(self):
#             print(f"{self.name} трансформируется в МАШИНУ!")
#
#     def attack(self):  # ← 4 пробела отступа!
#             print(
#                 f"[автобот] {self.name} защищает людей и стреляет из нейтрализующей пушки '{self.weapon.name}' — урон: {self.weapon.damage}")
#
# class Deception(Transformer):
#     def transform(self):
#         print(f"{self.name} трансформируется в САМОЛЁТ!")
#
#     def attack(self):
#         print(f"[десептикон] {self.name} уничтожает все вокруг с помощью плутона'{self.weapon.name}' - урон: {self.weapon.damage}")
#
#
# # оружия
# blaster = Weapon("Бластер", 50)
# sword = Weapon("Энергомеч", 70)
# cannon = Weapon("Пушка", 90)
# elemental_gun = Weapon("Елементальная пушка", 130)
# pluton = Weapon("Плутон",200)
#
#
# # Персонажи
# optimus = Autobot("Оптимус Прайм", 100, 90, blaster)
# bumblebee = Autobot("Бамблби", 80, 85, sword)
# megatron = Deception("Мегатрон", 20, 120, cannon)
# cybertron = Deception("Кибертрон", 120, 150, elemental_gun)
# cosmotron = Deception("Космотрон", 150, 200, pluton)
# younger_tron = Deception("Юныйтрон", 50, 50,blaster)
#
#
# transformers = [optimus, bumblebee, megatron, cybertron, cosmotron, younger_tron]
#
# for t in transformers:
#     t.attack()
# print(optimus.get_health())   # 100
# optimus.set_health(75)
# print(optimus.get_health())   # 75
# optimus.set_health(-10)       # Оптимус Прайм мёртв!
# print(optimus.get_health())   # 0
# optimus.set_health(200)       # Максимальное здоровье — 100!
# print(optimus.get_health())   # 100
#
# print(optimus.get_strength())   # 90
# optimus.set_strength(50)
# print(optimus.get_strength())   # 50
# optimus.set_strength(-5)        # потерял всю силу!
# print(optimus.get_strength())   # 0
# optimus.set_strength(300)       # Максимальное — 200!
# print(optimus.get_strength())   # 200
#
# # Проверяем интерфейс
# equipment_list = [Gun(), Shield(), Scanner()]
#
# for e in equipment_list:
#     e.use()

from abc import ABC, abstractmethod
import random

# =================== ОБОРУДОВАНИЕ ===================
class Equipment(ABC):
    @abstractmethod
    def use(self):
        pass

class Gun(Equipment):
    def use(self):
        print("Активирует пушку — БАМ!")

class Shield(Equipment):
    def use(self):
        print("Активирует щит — защита!")

# =================== ОРУЖИЕ ===================
class Weapon:
    def __init__(self, name, damage):
        self.name = name
        self.damage = damage

# =================== ТРАНСФОРМЕР ===================
class Transformer:
    def __init__(self, name, health, strength, weapon):
        self.name = name
        self.__health = health
        self.__strength = strength
        self.weapon = weapon

    def get_health(self):
        return self.__health

    def set_health(self, value):
        if value < 0:
            self.__health = 0
        else:
            self.__health = value

    def get_strength(self):
        return self.__strength

    def is_alive(self):
        return self.__health > 0

    def attack(self, enemy):
        damage = self.weapon.damage + random.randint(-10, 10)
        enemy.set_health(enemy.get_health() - damage)
        print(f"{self.name} атакует {enemy.name} — урон: {damage} | HP {enemy.name}: {enemy.get_health()}")

    def info(self):
        print(f"{self.name} | HP: {self.__health} | Оружие: {self.weapon.name}")

# =================== КЛАССЫ ===================
class Autobot(Transformer):
    def transform(self):
        print(f"{self.name} трансформируется в МАШИНУ!")

class Deception(Transformer):
    def transform(self):
        print(f"{self.name} трансформируется в САМОЛЁТ!")

# =================== ИГРА ===================
blaster = Weapon("Бластер", 35)
cannon = Weapon("Пушка", 40)
pluton = Weapon("Плутон",200)

optimus = Autobot("Оптимус Прайм", 100, 90, blaster)
megatron = Deception("Мегатрон", 100, 120, cannon)
younger_tron = Deception("Юныйтрон", 50, 50,pluton)

print("=" * 40)
print("   БИТВА ТРАНСФОРМЕРОВ НАЧИНАЕТСЯ!")
print("=" * 40)
optimus.info()
megatron.info()
younger_tron.info()
print("=" * 40)

round_num = 1
while optimus.is_alive() and megatron.is_alive() and younger_tron.is_alive():
    print(f"\n--- Раунд {round_num} ---")
    optimus.attack(megatron)
    younger_tron.attack(optimus)
    if megatron.is_alive():
        megatron.attack(optimus)
    if younger_tron.is_alive():
       younger_tron.attack(optimus)
    round_num += 1

print("\n" + "=" * 40)
fighters = [optimus, megatron, younger_tron]
for f in fighters:
    if f.is_alive():
        print(f"ПОБЕДИТЕЛЬ: {f.name}!")
print("=" * 40)