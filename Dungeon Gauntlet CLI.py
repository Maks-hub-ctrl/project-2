import json
import random


RECORD_FILE = "record.json"


class Character:
    def __init__(self, name, hp, damage):
        self.name = name
        self.hp = hp
        self.damage = damage

    def is_alive(self):
        return self.hp > 0

    def attack(self, other):
        hit = random.randint(1, self.damage)

        if random.random() < 0.2:
            hit *= 2
            print("Критический удар!")

        other.hp -= hit
        print(
            f"{self.name} бьёт {other.name} на {hit}. "
            f"У {other.name} осталось {max(other.hp, 0)} HP"
        )


class Hero(Character):
    def __init__(self, name):
        super().__init__(name, hp=100, damage=15)
        self.potions = 2

    def heal(self):
        if self.potions == 0:
            print("Зелий не осталось!")
        else:
            self.potions -= 1
            self.hp += 30
            print(f"{self.name} выпил зелье. HP: {self.hp}")

    def defence(self):
        self.hp += 50
        print(f"{self.name} использовал защиту. HP: {self.hp}")


def choose_action():
    while True:
        choice = input("Действие: 1 - атака, 2 - зелье, 3 - защита: ").strip()
        if choice in ("1", "2", "3"):
            return choice
        print("Введите 1, 2 или 3")


def load_record():
    try:
        with open(RECORD_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return 0


def save_record(record):
    with open(RECORD_FILE, "w", encoding="utf-8") as file:
        json.dump(record, file)


def fight(hero, monster):
    print(f"\nПоявился {monster.name}!")
    while hero.is_alive() and monster.is_alive():
        action = choose_action()
        if action == "1":
            hero.attack(monster)
        elif action == "2":
            hero.heal()
        else:
            hero.defence()

        if monster.is_alive():
            monster.attack(hero)

    return hero.is_alive()


def main():
    name = input("Имя героя: ").strip()
    hero = Hero(name)
    monsters = [
        Character("Гоблин", 40, 8),
        Character("Орк", 60, 12),
        Character("Дракон", 100, 18),
    ]

    record = load_record()
    print(f"Текущий рекорд: {record}")
    defeated = 0

    for monster in monsters:
        if not fight(hero, monster):
            print("\nВы проиграли...")
            break

        defeated += 1
        print(f"{monster.name} побеждён!")

    if defeated == len(monsters):
        print("\nВы победили всех монстров!")

    if defeated > record:
        save_record(defeated)
        print("Новый рекорд!")


if __name__ == "__main__":
    main()
