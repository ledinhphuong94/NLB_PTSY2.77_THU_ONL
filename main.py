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
ENEMY_MAX_SPEED = 5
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
score = 0
missed = 0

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

    def fire(self):
        bullet = Bullet(BULLET_IMG, self.rect.centerx, self.rect.top, 15, 20, BULLET_SPEED)
        bullets.add(bullet)

class Enemy(GameSprite):
    def update(self):
        global missed
        self.rect.y += self.speed

        if self.rect.top > WINDOW_HEIGH:
            self.rect.y = -40
            self.rect.x = randint(10, WINDOW_WIDTH - 100)
            missed += 1

class Bullet(GameSprite):
    def update(self):
        self.rect.y -= self.speed

        if self.rect.bottom < 0:
            self.kill()


def handle_bullet_collide():
    global score
    hits = sprite.groupcollide(bullets, enemies, True, True)
    for i in hits:
        enemy = Enemy(ENEMY_IMG, randint(10, WINDOW_WIDTH - 100), -40, 80, 50, randint(ENEMY_MIN_SPEED, ENEMY_MAX_SPEED))
        enemies.add(enemy)
        score += 1
    
# game loop
window = display.set_mode((WINDOW_WIDTH, WINDOW_HEIGH))
display.set_caption("Spaceship Shooter")
background = transform.scale(image.load(BACKGROUND_IMG), (WINDOW_WIDTH, WINDOW_HEIGH))
player = Player(PLAYER_IMG, 5, WINDOW_HEIGH - 100, 80, 100, PLAYER_SPEED)
enemies = sprite.Group()
bullets = sprite.Group()

for i in range(ENEMY_COUNT):
    enemy = Enemy(ENEMY_IMG, randint(10, WINDOW_WIDTH - 100), -40, 80, 50, randint(ENEMY_MIN_SPEED, ENEMY_MAX_SPEED))
    enemies.add(enemy)

running = True
finish = False

while running:

    for e in event.get():
        if e.type == QUIT:
            running = False

        if e.type == KEYDOWN and e.key == K_SPACE:
            fire_sound.play()
            player.fire()

    if not finish:
        window.blit(background, (0,0))
        
        player.update()
        enemies.update()
        bullets.update()
        player.draw(window)
        enemies.draw(window)
        bullets.draw(window)
        handle_bullet_collide()
        
        SCORE_TEXT = font_small.render(str(score), True, WHITE)
        window.blit(SCORE_TEXT, (20, 20))

        if score >= GOAL_SCORE:
            finish = True
            window.blit(WIN_TEXT, (200, 200)) 

        if sprite.spritecollide(player, enemies, False) or missed >= MAX_MISSED:
            finish =True
            window.blit(LOSE_TEXT, (200, 200))

    display.update()
    clock.tick(FPS)

