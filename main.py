from pygame import *
from random import randint

# Config
WINDOW_WIDTH = 700
WINDOW_HEIGH = 500
GOAL_SCORE = 20
MAX_MISSED = 5
ENEMY_COUNT = 5
PLAYER_SPEED = 10
BULLET_SPEED = 20
ENEMY_MIN_SPEED = 1
ENEMY_MAX_SPEED = 8
BACKGROUND_IMG = "galaxy.jpg"
PLAYER_IMG = "rocket.png"
ENEMY_IMG = "ufo.png"
BULLET_IMG = "bullet.png"
BACKGROUND_SOUND = "space.ogg"
FIRE_SOUND = "fire.ogg"

WHITE = (255, 255, 255)
RED = (180, 0, 0)
FPS = 60
clock = time.Clock()


font.init()
font_large = font.Font(None, 80)
font_medium = font.Font(None, 50)
font_small = font.Font(None, 36)

WIN_TEXT = font_large.render("YOU WIN!", True, WHITE)
LOSE_TEXT = font_large.render("YOU LOSE!!!", True, RED)

mixer.init()
# background music
mixer.music.load(BACKGROUND_SOUND)
mixer.music.play()

fire_sound = mixer.Sound(FIRE_SOUND)

score = 0
missed = 0

class GameSprite(sprite.Sprite):
    def __init__(self, image_path, x, y, width, height, speed):
        super().__init__()
        self.image = transform.scale(image.load(image_path), (width, height))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.speed = speed

    def draw(self, surface):
        surface.blit(self.image, self.rect)

class Player(GameSprite):
    def update(self):
        keys = key.get_pressed()

        if keys[K_LEFT] and self.rect.left > 5:
            self.rect.x -= self.speed
        if keys[K_RIGHT] and self.rect.right < WINDOW_WIDTH:
            self.rect.x += self.speed




# game loop
window = display.set_mode((WINDOW_WIDTH, WINDOW_HEIGH))
display.set_caption("Spaceship Shooter")
background = transform.scale(image.load(BACKGROUND_IMG), (WINDOW_WIDTH, WINDOW_HEIGH))
player = Player(PLAYER_IMG, 5, WINDOW_HEIGH - 100, 80, 100, PLAYER_SPEED)


running = True
finish = False

while running:

    for e in event.get():
        if e.type == QUIT:
            running = False

    window.blit(background, (0,0))
    player.update()

    player.draw(window)
    
    display.update()
    clock.tick(FPS)

