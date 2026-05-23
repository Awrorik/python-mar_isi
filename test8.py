class Animal:
    def __init__(self, name, age):
        self.name=name
        self.age=age

class WildAnimal(Animal):
    def __init__(self, name, age, danger):
     super().__init__(name,age)
     self.danger=danger

class Predator(WildAnimal):
    def __init__(self,name,age,danger):
     super().__init__(name,age,danger)
     self.danger=danger
     self.food=["Мясо,курица,свинина"]

class Lion(Predator):
    def __init__(self,name,age,danger):
     super().__init__(name, age, danger)

class Tiger(Predator):
    def __init__(self, name, age, danger):
        super().__init__(name, age, danger)

class Wolf(Predator):
    def __init__(self, name, age, danger):
        super().__init__(name, age, danger)

class Herbivorous(WildAnimal):
    def __init__(self, name, age, danger,amount_grass):
        super().__init__(name, age, danger)
        self.amount_grass=amount_grass

class Wildebeest(Herbivorous):
    def __init__(self, name, age, danger,amount_grass, horn_power):
        super().__init__(name, age, danger,amount_grass)
        self.amount_grass=amount_grass
        self.horn_power=horn_power

class Hare(Herbivorous):
    def __init__(self, name, age, danger,amount_grass ,jumps_power):
        super().__init__(name, age, danger,amount_grass)
        self.jumps_power=jumps_power

class Dear(Herbivorous):
    def __init__(self, name, age, danger,amount_grass,speed_running ):
        super().__init__(name, age, danger,amount_grass)
        self.speed_running=speed_running


D1=Dear("олененок", 6 ,8,20,1000)
h1=Hare("зайчик", 3,6,40,200)
w1=Wildebeest("Антилопа гну",20,30,50,2000)
wl1=Wolf("Волк", 10,30)
t1=Tiger("тигор", 10,30)
l1=Lion("Лев", 30,1000,)


