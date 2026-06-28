import pygame
from random import randint, choice

pygame.init()

WIDTH, HEIGHT = 500, 500
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Mini Games")

clock = pygame.time.Clock()
FPS = 40

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
BLUE = (17, 12, 92)
GREEN = (40, 180, 80)
RED = (220, 60, 60)
YELLOW = (240, 220, 40)

font_big = pygame.font.SysFont("Arial", 42)
font_mid = pygame.font.SysFont("Arial", 28)
font_small = pygame.font.SysFont("Arial", 22)


def load_img(name, w=None, h=None):
    img = pygame.image.load(name).convert_alpha()
    if w and h:
        img = pygame.transform.scale(img, (w, h))
    return img


def draw_text(text, x, y, font, color=WHITE):
    label = font.render(text, True, color)
    screen.blit(label, (x, y))


def draw_button(text, rect, color):
    pygame.draw.rect(screen, color, rect, border_radius=12)
    pygame.draw.rect(screen, WHITE, rect, 2, border_radius=12)

    label = font_mid.render(text, True, WHITE)
    x = rect.x + (rect.w - label.get_width()) // 2
    y = rect.y + (rect.h - label.get_height()) // 2
    screen.blit(label, (x, y))


class Sprite:
    def __init__(self, x, y, img, w=24, h=24):
        self.img = load_img(img, w, h)
        self.rect = pygame.Rect(x, y, w, h)

    def draw(self, surface):
        surface.blit(self.img, (self.rect.x, self.rect.y))



#FLAPPY BIRD


class FlappyLabel(Sprite):
    def __init__(self, x, y, img, count, dx, dy):
        super().__init__(x, y, img, 30, 30)
        self.count = count
        self.dx = dx
        self.dy = dy
        self.font = pygame.font.SysFont("Arial", 28)

    def draw(self, surface):
        surface.blit(self.img, (self.rect.x, self.rect.y))
        text = self.font.render(str(self.count), True, WHITE)
        surface.blit(text, (self.rect.x + self.dx, self.rect.y + self.dy))


class FlappyWall:
    def __init__(self):
        self.rects = []
        self.img = load_img("wall.png", 60, 250)

        x = 500
        for i in range(3):
            self.add_pipe_pair(x)
            x += 200

    def add_pipe_pair(self, x):
        y = randint(-120, -20)

        top = pygame.Rect(x, y, 60, 250)
        bottom = pygame.Rect(x, y + 350, 60, 250)

        self.rects.append(top)
        self.rects.append(bottom)

    def randomize_pair(self, i):
        if i % 2 == 1:
            i -= 1

        x = randint(520, 750)
        y = randint(-120, -20)

        self.rects[i].x = x
        self.rects[i].y = y

        self.rects[i + 1].x = x
        self.rects[i + 1].y = y + 350

    def update(self):
        for i in range(len(self.rects)):
            self.rects[i].x -= 2

            if self.rects[i].x < -80:
                self.randomize_pair(i)

    def draw(self, surface):
        for rect in self.rects:
            surface.blit(self.img, (rect.x, rect.y))


class Bird(Sprite):
    def __init__(self, x, y):
        super().__init__(x, y, "b1.png", 36, 28)

        self.frames = [
            load_img("b1.png", 36, 28),
            load_img("b2.png", 36, 28)
        ]

        self.frame = 0
        self.anim_timer = 0
        self.dy = 0
        self.hp = 3
        self.touch_timer = 0

    def animate(self):
        self.anim_timer += 1

        if self.anim_timer >= 8:
            self.anim_timer = 0

            if self.frame == 0:
                self.frame = 1
            else:
                self.frame = 0

            self.img = self.frames[self.frame]

    def update(self):
        self.dy += 0.35

        if self.dy > 7:
            self.dy = 7

        self.rect.y += int(self.dy)

        if self.rect.y < 0:
            self.rect.y = 0
            self.dy = 0

        if self.rect.y > HEIGHT - self.rect.h:
            self.rect.y = HEIGHT - self.rect.h
            self.hp = 0

        if self.touch_timer > 0:
            self.touch_timer -= 1

        self.animate()

    def jump(self):
        self.dy = -7

    def collide(self, wall):
        for pipe in wall.rects:
            if self.rect.colliderect(pipe):
                if self.touch_timer == 0:
                    self.hp -= 1
                    self.touch_timer = 40
                    self.rect.y += 25
                break


def flappy_countdown(fon):
    for count in [3, 2, 1]:
        start_count = pygame.time.get_ticks()
        waiting = True

        while waiting:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return "quit"

            screen.blit(fon, (0, 0))

            text = font_big.render(str(count), True, WHITE)
            screen.blit(
                text,
                (
                    WIDTH // 2 - text.get_width() // 2,
                    HEIGHT // 2 - text.get_height() // 2
                )
            )

            pygame.display.flip()
            clock.tick(FPS)

            if pygame.time.get_ticks() - start_count >= 700:
                waiting = False

    start_text_time = pygame.time.get_ticks()
    waiting = True

    while waiting:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "quit"

        screen.blit(fon, (0, 0))
        draw_text("START!", 170, 220, font_big, WHITE)

        pygame.display.flip()
        clock.tick(FPS)

        if pygame.time.get_ticks() - start_text_time >= 500:
            waiting = False

    return "start"


def flappy_game():
    fon = load_img("fon.png", WIDTH, HEIGHT)

    wall = FlappyWall()
    bird = Bird(100, 220)

    hp_label = FlappyLabel(15, 15, "hp.png", bird.hp, 38, 0)
    time_label = FlappyLabel(370, 15, "time.png", 60, 38, 0)

    countdown_result = flappy_countdown(fon)

    if countdown_result == "quit":
        return "quit"

    start_ticks = pygame.time.get_ticks()
    result = "menu"

    game = True

    while game:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "quit"

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    bird.jump()

        seconds = (pygame.time.get_ticks() - start_ticks) // 1000
        time_left = 60 - seconds

        screen.blit(fon, (0, 0))

        wall.update()
        wall.draw(screen)

        bird.update()
        bird.collide(wall)
        bird.draw(screen)

        hp_label.count = bird.hp
        time_label.count = time_left

        hp_label.draw(screen)
        time_label.draw(screen)

        draw_text("SPACE - jump", 170, 465, font_small, WHITE)

        if bird.hp <= 0:
            result = "lose"
            game = False

        if time_left <= 0:
            result = "win"
            game = False

        pygame.display.flip()
        clock.tick(FPS)

    return flappy_end_screen(result)


def flappy_end_screen(result):
    if result == "win":
        img = load_img("b_win.png", WIDTH, HEIGHT)
        text = "YOU WIN"
    else:
        img = load_img("b_lose.png", WIDTH, HEIGHT)
        text = "YOU LOSE"

    button_menu = pygame.Rect(130, 390, 240, 55)

    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "quit"

            if event.type == pygame.MOUSEBUTTONDOWN:
                if button_menu.collidepoint(event.pos):
                    return "menu"

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    return "menu"

        screen.blit(img, (0, 0))
        draw_text(text, 160, 80, font_big, WHITE)
        draw_button("Back to menu", button_menu, GREEN)

        pygame.display.flip()
        clock.tick(FPS)



#PACMAN


maze_map = [
    "111111111111111",
    "100000001000001",
    "101101101011011",
    "100000000000001",
    "110010111010111",
    "100010010010001",
    "110011000110111",
    "100000020000001",
    "110001121100111",
    "100101222100001",
    "110001111100111",
    "100100000001001",
    "101101111101101",
    "130000010000001",
    "111111111111111"
]


enemies = []


class Enemy(Sprite):
    def __init__(self, x, y, img):
        super().__init__(x, y, img, 28, 28)
        self.speed = 2
        self.dir = choice(["left", "right", "up", "down"])
        self.timer = 0

    def change_dir(self):
        self.dir = choice(["left", "right", "up", "down"])

    def move(self, maze):
        old_x = self.rect.x
        old_y = self.rect.y

        if self.dir == "left":
            self.rect.x -= self.speed
        elif self.dir == "right":
            self.rect.x += self.speed
        elif self.dir == "up":
            self.rect.y -= self.speed
        elif self.dir == "down":
            self.rect.y += self.speed

        hit_wall = False

        for wall in maze.walls:
            if self.rect.colliderect(wall):
                hit_wall = True

        if hit_wall:
            self.rect.x = old_x
            self.rect.y = old_y
            self.change_dir()

        self.timer += 1

        if self.timer >= 30:
            self.timer = 0

            if randint(1, 3) == 1:
                self.change_dir()


class Maze:
    def __init__(self):
        self.walls = []
        self.dots = []
        self.w_img = load_img("wall.png", 32, 32)
        self.d_img = load_img("dot.png", 18, 18)
        self.create_wall()

    def create_wall(self):
        x = 10
        y = 10
        count = 0

        for line in maze_map:
            for num in line:
                if num == "1":
                    self.walls.append(pygame.Rect(x, y, 32, 32))

                elif num == "0":
                    self.dots.append(pygame.Rect(x + 7, y + 7, 18, 18))

                elif num == "2":
                    if count < 5:
                        enemies.append(Enemy(x, y, f"g{count + 1}.png"))
                        count += 1

                x += 32

            y += 32
            x = 10

    def draw(self, surface):
        for wall in self.walls:
            surface.blit(self.w_img, (wall.x, wall.y))

        for dot in self.dots:
            surface.blit(self.d_img, (dot.x, dot.y))


class Player(Sprite):
    def __init__(self, x, y):
        super().__init__(x, y, "pR_open.png", 28, 28)

        self.speed = 3
        self.dx = 0
        self.dy = 0
        self.direction = "right"

        self.hp = 3
        self.score = 0

        self.touch_timer = 0
        self.anim_timer = 0
        self.open_mouth = True

        self.images = {
            "right_open": load_img("pR_open.png", 28, 28),
            "right_close": load_img("pR_close.png", 28, 28),
            "left_open": load_img("pL_open.png", 28, 28),
            "left_close": load_img("pL_close.png", 28, 28),
            "up_open": load_img("pU_open.png", 28, 28),
            "up_close": load_img("pU_close.png", 28, 28),
            "down_open": load_img("pD_open.png", 28, 28),
            "down_close": load_img("pD_close.png", 28, 28),
        }

    def animate(self):
        self.anim_timer += 1

        if self.anim_timer >= 7:
            self.anim_timer = 0

            if self.open_mouth:
                self.open_mouth = False
            else:
                self.open_mouth = True

        if self.direction == "right":
            if self.open_mouth:
                self.img = self.images["right_open"]
            else:
                self.img = self.images["right_close"]

        elif self.direction == "left":
            if self.open_mouth:
                self.img = self.images["left_open"]
            else:
                self.img = self.images["left_close"]

        elif self.direction == "up":
            if self.open_mouth:
                self.img = self.images["up_open"]
            else:
                self.img = self.images["up_close"]

        elif self.direction == "down":
            if self.open_mouth:
                self.img = self.images["down_open"]
            else:
                self.img = self.images["down_close"]

    def move(self):
        keys = pygame.key.get_pressed()

        self.dx = 0
        self.dy = 0

        if keys[pygame.K_LEFT]:
            self.dx = -self.speed
            self.direction = "left"

        elif keys[pygame.K_RIGHT]:
            self.dx = self.speed
            self.direction = "right"

        elif keys[pygame.K_UP]:
            self.dy = -self.speed
            self.direction = "up"

        elif keys[pygame.K_DOWN]:
            self.dy = self.speed
            self.direction = "down"

    def update(self, maze):
        self.move()

        old_x = self.rect.x
        old_y = self.rect.y

        self.rect.x += self.dx

        for wall in maze.walls:
            if self.rect.colliderect(wall):
                self.rect.x = old_x

        self.rect.y += self.dy

        for wall in maze.walls:
            if self.rect.colliderect(wall):
                self.rect.y = old_y

        for dot in maze.dots[:]:
            if self.rect.colliderect(dot):
                maze.dots.remove(dot)
                self.score += 1

        for enemy in enemies:
            if self.rect.colliderect(enemy.rect):
                if self.touch_timer == 0:
                    self.hp -= 1
                    self.touch_timer = 60
                    self.rect.x = 42
                    self.rect.y = 426

        if self.touch_timer > 0:
            self.touch_timer -= 1

        self.animate()


class PacmanLabel:
    def __init__(self, x, y, img, text, font_size=26, color=WHITE):
        self.x = x
        self.y = y
        self.img = load_img(img, 28, 28)
        self.text = text
        self.font = pygame.font.SysFont("Arial", font_size)
        self.color = color

    def update(self, text):
        self.text = text

    def draw(self, surface):
        surface.blit(self.img, (self.x, self.y))
        label = self.font.render(str(self.text), True, self.color)
        surface.blit(label, (self.x + 35, self.y))


def pacman_start_screen():
    button = pygame.Rect(145, 300, 210, 60)

    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "quit"

            if event.type == pygame.MOUSEBUTTONDOWN:
                if button.collidepoint(event.pos):
                    return "start"

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    return "start"

        screen.fill(BLUE)
        draw_text("PACMAN", 155, 110, font_big, YELLOW)
        draw_button("START", button, GREEN)
        draw_text("Arrows - move", 170, 390, font_small, WHITE)

        pygame.display.flip()
        clock.tick(FPS)


def pacman_game():
    global enemies

    start = pacman_start_screen()

    if start == "quit":
        return "quit"

    enemies = []
    maze = Maze()
    player = Player(42, 426)

    score_label = PacmanLabel(15, 465, "dot.png", "0")
    hp_label = PacmanLabel(370, 465, "hp.png", "3")

    result = "menu"

    game = True

    while game:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "quit"

        screen.fill(BLUE)

        maze.draw(screen)

        for enemy in enemies:
            enemy.move(maze)
            enemy.draw(screen)

        player.update(maze)
        player.draw(screen)

        score_label.update(player.score)
        hp_label.update(player.hp)

        score_label.draw(screen)
        hp_label.draw(screen)

        if player.hp <= 0:
            result = "lose"
            game = False

        if len(maze.dots) == 0:
            result = "win"
            game = False

        pygame.display.flip()
        clock.tick(FPS)

    return pacman_end_screen(result)


def pacman_end_screen(result):
    end_img = load_img("end.png", WIDTH, HEIGHT)
    button_menu = pygame.Rect(130, 390, 240, 55)

    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "quit"

            if event.type == pygame.MOUSEBUTTONDOWN:
                if button_menu.collidepoint(event.pos):
                    return "menu"

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    return "menu"

        screen.blit(end_img, (0, 0))

        if result == "win":
            draw_text("YOU WIN", 165, 100, font_big, GREEN)
        else:
            draw_text("YOU LOSE", 145, 100, font_big, RED)

        draw_button("Back to menu", button_menu, GREEN)

        pygame.display.flip()
        clock.tick(FPS)

#ГОЛОВНЕ МЕНЮ

def main_menu():
    flappy_btn = pygame.Rect(105, 190, 290, 60)
    pacman_btn = pygame.Rect(105, 270, 290, 60)
    exit_btn = pygame.Rect(105, 350, 290, 60)

    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "quit"

            if event.type == pygame.MOUSEBUTTONDOWN:
                if flappy_btn.collidepoint(event.pos):
                    return "flappy"

                elif pacman_btn.collidepoint(event.pos):
                    return "pacman"

                elif exit_btn.collidepoint(event.pos):
                    return "quit"

        screen.fill(BLACK)

        draw_text("MINI GAMES", 120, 80, font_big, WHITE)

        draw_button("Flappy Bird", flappy_btn, GREEN)
        draw_button("Pacman", pacman_btn, GREEN)
        draw_button("Exit", exit_btn, RED)

        pygame.display.flip()
        clock.tick(FPS)

state = "menu"

while True:
    if state == "menu":
        state = main_menu()

    elif state == "flappy":
        state = flappy_game()

    elif state == "pacman":
        state = pacman_game()

    elif state == "quit":
        break

    else:
        state = "menu"

pygame.quit()