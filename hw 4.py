class Character:
    def __init__(self, name, level,health):
        self.name = name
        self.level=level
        self.health=health
        self.inventory = []

    def attack(self):
        print("атакует")

    def info(self):
        print("імя", self.name)
        print("здоровье", self.health)
        print("уровень", self.level)

    def add_item(self, item):
        self.inventory.append(item)
        print("добавлен в инвентарь",item)

    def show_inventory(self):
        print("Инвентарь:", self.inventory)

    def show_inventory(self):
        print("Инвентарь:", self.inventory)

class Warrior (Character):
    def __init__(self, name, level, health , endurance,evades):
        super().__init__(name,level, health)
        self.endurance=endurance
        self.level=level
        self.evades=evades

    def info(self):
        super().info()
        print("выносливость",self.endurance)

    def attack(self):
        print("воин атакует мечом")

    def fight(self):
        super().info()
        print("воин ухиляеться",self.evades)


class Mage(Character):
    def __init__(self, name, level ,health , magic_control,writes_spells,brew_potions):
        super().__init__(name, level, health )
        self.brew_potions=brew_potions
        self.magic_control=magic_control
        self.writes_spells=writes_spells


    def info(self):
        super().info()
        print("Варю зелья 🫡",self.brew_potions)

    def attack(self):
        print("маг атакует магией")

    def magic_control (self):
        super().info()
        print(" контролирует магиию ",self.magic_control)

    def writes_spells(self):
        super().info()
        print("пишет заклинания",self.writes_spells)


class Archer(Character):

    def __init__(self, name,shooting,health,level, takes_aim):
        super().__init__(name,level , health)
        self.shooting=shooting
        self.takes_aim=takes_aim

    def magic_control (self):
         super().info()
         print("Стреляет", self.shooting)

    def attack(self):
        print("лучник атакует стрелами")

    def writes_spells(self):
        super().info()
        print("Прицеливаеться",self.takes_aim)


ch1= Character("Главец", 100,300)
ch1.info()
wrr1=Warrior("Воин",90,290,1000, 100)
wrr1.info()
mg1=Mage("Маг",400,170,500,1000,2000)
mg1.info()
ar1=Archer("Лучник",150,300,150,1000)
characters=[ch1,wrr1,mg1,ar1]
for i in characters:
    i.info()
    i.attack()

wrr1.add_item("мечь")
wrr1.show_inventory()
print("Воин",wrr1.inventory)
ar1.add_item("лук")
ar1.show_inventory()
print("Лучник",ar1.inventory)
mg1.add_item("посох")
mg1.show_inventory()
print("Маг",mg1.inventory)
