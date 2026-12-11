import random
import time
from datetime import datetime

TOPICS = {

    "exit": ["вихід", "стоп", "бувай"],
    "help": ["допомога", "help", "що вмієш"],
    "greeting": ["привіт", "вітаю", "добрий день"],
    "time": ["котра година", "скільки часу", "час"],
    "joke": ["жарт", "анекдот", "пожартуй"],
    "quote": ["цитата", "мудрість", "порада"],
    "weather": ["погода", "дощ", "сонце"]
}


def main():
    say(f"Привіт! Я {NAME}, Настрій для - {MOOD}")
    say("Напиши <<допомога>>, щоб побачити команди.")
    while True:
        user_text = input("Ти:")
        topic = analyze(user_text)
        if topic == "exit":
            say("До зустрічі")
            break
        action = ACTIONS.get(topic)
        if action:
            say(action())
        else:
            say("Цього я ще не вмію. Напиши допомогаю")

        if __name__ == "__main__":
            main()


NAME = "Мобильный Оператор"
DELAY = 0.3

GREETINGS = {
    "бадьорий ": ["Привіт привіт! ", "Який тариф хочвешь подключить?"],
    "Спокійний": ["Так так, я слухаю", "добрий день."],
    "Веселий": ["Доброго часу суток!, Чим можу допомогти?"]

}

JOKES = {"Баг - це не помилка , А фішка ",
         "Чому програмісти люблять темну тему ? Світло притягує баги!"}

QUOTES = [
    "Навіть перший шлях твого номеру починається з тарифу",
    "Помилки - це доказ того що ти намагаешся",
    "Головне - не здаватися,навіть якщо методика дивна"
]

WEATHER = [
    "Сонячно, +5C , ідеально для прогулянки",
    "хмарно,+1C , час випити чаю."
    "невеликий сніг, -4C, можна йти грати у сніжки"
]

TARUFS = [
    "Який тариф ви хотіли б підключити?",
    "Яку кількість інтиернету ви б предпочли?",
    "Чи потрібен вам роумінг?"
    "Тарифний оператор на звязку"
]

MOOD = random.choice(list(GREETINGS))


def get_response(user_text):
    text = user_text.lower()
    if "привіт" in text:
        return "Привіт-привіт"
    if "жарт" in text:
        return "Баг - це не помилка, це фішка"
    if "час" in text:
        return "хм, час- це відносно"
    if "Тариф" in text:
        return "Вас вітає тарифний оператор чим могу допомогти?"
    return "Цього я ще не вмію. Навчи мене"


print("{NAME}: Привіт! я твій помічник")
print("(напиши <<вихід>>, щоб закінчити)")
print("Напиши свій гороскоп ")
while True:
    user_text = input("Ти:")
    if user_text.lower() == "вихід":
        print("До зустрічі !")
        break
    print(f"{NAME} : {get_response(user_text)}")


    def say(text):
        """Друкує відповідь по літері, ніби асистент пише"""
        print(f"{NAME} :", end="")
        for ch in text:
            print(ch, end="", flush=True)
            time.sleep(DELAY)
            print()


    def analyze(user_text):
        """Визначає тему запиту за ключовими словами."""
        text = user_text.lower()
        for topic, words in TOPICS.items():
            for word in words:
                if word in text:
                    return topic
        return "unknown"


    def do_greeting():
        return random.choice(GREETINGS[MOOD])


    def do_time():
        return "Зараз " + datetime.now().strftime("%H:%M")


    def do_joke():
        return random.choice(JOKES)


    def do_quote():
        return random.choice(QUOTES)


    def do_weather():
        return "Навчальний прогноз: " + random.choice(WEATHER)


    def do_help():
        return "вмію: привіт, час,жарт,цитата,погода,вихід"


    def do_tarufs():
        return random.choice(TARUFS)


    ACTIONS = {
        "greeting": do_greeting,
        "time": do_time,
        "joke": do_joke,
        "quote": do_quote,
        "weather": do_weather,
        "help": do_help,
        "tarufs": do_tarufs
    }
