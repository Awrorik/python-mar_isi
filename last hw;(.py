class BankAccount:
    def __init__(self, money):
        self.money = money

    def withdraw(self, amount):

        if amount <= 0:
            raise ValueError("Нельзя снимать меньше  0")

        if amount <= self.money:
            self.money -= amount
            print("Снято успешно")
            print("Остаток:", self.money)

        else:
            if input("Кредит? y/n: ") == "y":

                credit_suma = amount - self.money
                days = int(input("На сколько дней?:"))

                if days <= 30:
                    percent = 0.03
                else:
                    percent = 0.04
                pay = credit_suma + credit_suma * percent
                self.money = 0
                print("Кредит:", credit_suma)
                print("Вернуть:", pay)
            else:
                print("Недостаточно средств")

    def add_money(self):
        amount = int(input("На какую сумму пополнить рахунок?: "))

        if amount < 0:
         print("Нельзя відємне число!!")

        if amount == 0:
            raise ValueError("нельзя ноль снимать")

        if amount > self.money:
            print("недостаточно средств для пополнения")
        else:
            print("Рахунок успешно пополнен")

account = BankAccount(100)
try:
    take = int(input("Скільки зняти? "))
    account.withdraw(take)

except ValueError as e:
    print("Помилка:", e)