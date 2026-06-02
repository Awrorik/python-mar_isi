# Forge support from Maria Malyh to Rudenko Elena:)
# Я выбрала вариант Б

class Character:
    def __init__(self, name, danger ) :
        self.name=name
        self.danger=danger
        self.hp = 100

    def info(self):
        print("Имя:", self.name)
        print("Опасность:", self.danger)
        print("HP:", self.hp)

    def attack(self):
        print("Персонаж атакует")

class Warrior(Character):
    def __init__(self,name,danger,sword,grenade):
        super().__init__(name,danger)
        self.sword=sword
        self.grenade=grenade

    def attack(self):
        print("Воин бьёт мечом!")

    def grenade_attack(self):
        print("Воин бросил гранату!")

class Mage(Character):
    def __init__(self,name,danger,fireball,potions,):
        super().__init__(name,danger)
        self.potions=potions
        self.fireball=fireball

    def heal(self):
        self.hp += 20
        print(self.name, "вылечился на 20 HP")

    def attack(self):
        print("Маг кидает огненный шар")

class Archer (Character):
    def __init__(self, name, danger,bow ,arrows):
        super().__init__(name, danger)
        self.bow=bow
        self.arrows=arrows

    def attack(self):
        print("Лучник стреляет из лука!")

class Assassin(Character):
    def __init__(self, name, danger,knife,poison):
        super().__init__( name, danger)
        self.knife=knife
        self.poison=poison

    def attack(self):
        print(" Убийца наносит скрытый удар!")

class STEPus_Droid(Character):
    def __init__(self, name, danger, critical_hit):
        super().__init__( name, danger)

        self.critical_hit=critical_hit

    def attack(self):
        print("Робот нанес критический удар!")


Ayasia=Character("Ayasia",29,)
souluk=Warrior("Souluk",30,40,34)
nector=Mage("Nector",35,29,41)
Ximmian=Archer("Ximmian",32,40,21)
Psicihass=Assassin("Psicihass",39,45,30)
STEPusDroid=STEPus_Droid("STEPusDroid",70,72)

fighters = [Ayasia, souluk, nector, Ximmian, Psicihass, STEPusDroid]
print("1 - Ayasia(Сharacter)")
print("2 - Souluk(Warrior)")
print("3 - Nector(Mage)")
print("4 - Ximmian(Archer)")
print("5 - Psicihass(Assassin)")
print("6 - STEPusDroid(Robot)")
fighter1 = int(input("выберите (цифру) первого бойца: "))
fighter2 = int(input("выберите (цифру) второго бойца: "))
fighter1 = fighters[fighter1 - 1]
fighter2 = fighters[fighter2 - 1]
fighter1.info()
fighter2.info()
round_num = 1
print("Раунд", round_num)
round_num += 1
print("опастнось", fighter1.danger, ",", fighter2.danger)
while fighter1.hp > 0 and fighter2.hp > 0:
    fighter1.attack()
    fighter2.hp -= fighter1.danger
    print(fighter2.name, "осталось", fighter2.hp, "HP")

    if fighter2.hp <= 0:
        print("победил", fighter1.name)
        break

    fighter2.attack()
    fighter1.hp -= fighter2.danger
    print(fighter1.name, "осталось", fighter1.hp, "HP")

    if fighter1.hp <= 0:
        print("победил", fighter2.name)
        break