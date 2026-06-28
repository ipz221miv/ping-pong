import random
import time
import pygame

pygame.mixer.init()




pygame.mixer.music.load("../sounds/kuzu420-terra-short-background-music-336035.mp3")
pygame.mixer.music.play(-1)

attack_sound = pygame.mixer.Sounygame.mixer.Sound("sounds/dragon-studio-sword-slice-393847.mp3")
heal_sound = pygame.mixer.Sound("../sounds/freesound_gamestudio-heal-sound-2-409138.mp3")
death_sound = pygame.mixer.Sound("../sounds/universfield-game-over-deep-male-voice-clip-352695.mp3")
win_sound = pygame.mixer.Sound("../sounds/puyopuyomegafan1234-winner-game-sound-404167.mp3")

def type_text(text, speed=0.03):
    for char in text:
        print(char, end="", flush=True)
        time.sleep(speed)
    print()


class Player:
    def __init__(self, name):
        self.name = name
        self.hp = 100
        self.attack = 20
        self.potions = 2
        self.has_key = False
        self.alive = True

    def show_status(self):
        type_text("\n--- Герой ---")
        type_text(f"Ім'я: {self.name}")
        type_text(f"HP: {self.hp}")
        type_text(f"Атака: {self.attack}")
        type_text(f"Зілля: {self.potions}")

    def heal(self):
        if self.potions > 0:
            heal_sound.play()

            self.hp += 30

            if self.hp > 100:
                self.hp = 100

            self.potions -= 1

            type_text("Ти використав зілля!")
            type_text(f"HP: {self.hp}")

        else:
            type_text("Зілля немає!")


class Enemy:
    def __init__(self, name, hp, attack):
        self.name = name
        self.hp = hp
        self.attack = attack


class Game:
    def __init__(self):
        type_text("=== ТАЄМНИЦЯ ПОКИНУТОГО ЗАМКУ ===", 0.05)

        name = input("Введи ім'я героя: ")

        self.player = Player(name)
        self.room = "entrance"

    def menu(self):
        while True:

            type_text("\n=== ГОЛОВНЕ МЕНЮ ===")
            print("1 - Почати гру")
            print("2 - Вийти")

            choice = input("> ")

            if choice == "1":
                self.start_game()
                break

            elif choice == "2":
                pygame.mixer.music.stop()
                type_text("До побачення!")
                break

            else:
                type_text("Невірний вибір!")

    def start_game(self):

        type_text("\nТи стоїш біля покинутого замку...")

        while self.player.alive:

            if self.room == "entrance":
                self.entrance()

            elif self.room == "hall":
                self.hall()

            elif self.room == "library":
                self.library()

            elif self.room == "basement":
                self.basement()

            elif self.room == "armory":
                self.armory()

            elif self.room == "treasure":
                self.treasure()

    def entrance(self):

        type_text("\nПеред тобою величезні ворота замку.")
        print("1 - Увійти")

        choice = input("> ")

        if choice == "1":
            self.room = "hall"

    def hall(self):

        type_text("\n=== ГОЛОВНИЙ ЗАЛ ===")
        print("1 - Бібліотека")
        print("2 - Підвал")
        print("3 - Зброярня")
        print("4 - Скарбниця")
        print("5 - Статус")

        choice = input("> ")

        if choice == "1":
            self.room = "library"

        elif choice == "2":
            self.room = "basement"

        elif choice == "3":
            self.room = "armory"

        elif choice == "4":
            self.room = "treasure"

        elif choice == "5":
            self.player.show_status()

    def library(self):

        type_text("\nТи входиш до старої бібліотеки...")
        type_text("Ти знаходиш древню карту замку!")

        enemy = Enemy("Привид", 50, 10)

        self.fight(enemy)

        self.room = "hall"

    def basement(self):

        type_text("\nТемний підвал...")
        type_text("Щось рухається у темряві!")

        enemy = Enemy("Кажан-мутант", 40, 15)

        self.fight(enemy)

        if self.player.alive:
            type_text("Ти знайшов ключ!")
            self.player.has_key = True

        self.room = "hall"

    def armory(self):

        type_text("\nТи знайшов старовинний меч!")
        type_text("Атака +10")

        self.player.attack += 10

        enemy = Enemy("Скелет", 60, 15)

        self.fight(enemy)

        self.room = "hall"

    def treasure(self):

        if not self.player.has_key:
            type_text("\nСкарбниця зачинена!")
            type_text("Спочатку знайди ключ.")
            self.room = "hall"
            return

        type_text("\nФІНАЛЬНИЙ БОС!")
        type_text("Дракон прокидається...")

        enemy = Enemy("Дракон", 120, 25)

        self.fight(enemy)

        if self.player.alive:

            win_sound.play()

            type_text("\nТи переміг дракона!")
            type_text("Ти знайшов легендарний скарб!")
            type_text("ПЕРЕМОГА!")

            pygame.mixer.music.stop()

            self.player.alive = False

    def fight(self, enemy):

        type_text(f"\nБій з {enemy.name}")

        while enemy.hp > 0 and self.player.hp > 0:

            print("\n1 - Атакувати")
            print("2 - Зілля")
            print("3 - Втекти")

            choice = input("> ")

            if choice == "1":

                attack_sound.play()

                damage = random.randint(
                    self.player.attack - 5,
                    self.player.attack + 5
                )

                enemy.hp -= damage

                type_text(f"Ти завдав {damage} урону")
                type_text(f"HP ворога: {max(enemy.hp, 0)}")

            elif choice == "2":

                self.player.heal()

            elif choice == "3":

                type_text("Ти втік!")

                return

            if enemy.hp > 0:

                damage = random.randint(
                    enemy.attack - 5,
                    enemy.attack + 5
                )

                self.player.hp -= damage

                type_text(
                    f"{enemy.name} завдав {damage} урону!"
                )

                type_text(
                    f"Твоє HP: {max(self.player.hp, 0)}"
                )

            if self.player.hp <= 0:

                death_sound.play()

                type_text("\nТи загинув...")
                type_text("ГРУ ЗАКІНЧЕНО")

                pygame.mixer.music.stop()

                self.player.alive = False
                return

        type_text(f"{enemy.name} переможений!")


game = Game()
game.menu()