from pygame import *

# 1. Size of the window
win_width = 700
win_height = 500
window = display.set_mode((win_width, win_height))
display.set_caption("Maze Game")

# 2. set background img & sound 
background = transform.scale(image.load("background3.png"), (win_width, win_height)) 
mixer.init()
mixer.music.load("jungles.ogg")
mixer.music.play()

# OOP Player, Enemy, Wall
# parent clas for sprites
class GameSprites(sprite.Sprite):
    # class constructor
    def __init__(self, player_image, player_x, player_y, player_speed):
        super().__init__()
        self.image = transform.scale(image.load(player_image), (55, 55)) 
        self.speed = player_speed

        # every sprite must have the rect property
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y

    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))
    
# create the Player class for player
class Player(GameSprites):
    def update(self):
        keys = key.get_pressed()
        # go up
        if keys[K_w] and self.rect.y > 0:
            self.rect.y -= self.speed
        # go down
        if keys[K_s] and self.rect.y < win_height - 60:
            self.rect.y += self.speed
        # go right
        if keys[K_d] and self.rect.x < win_width -60:
            self.rect.x += self.speed
        # go left
        if keys[K_a] and self.rect.x > 0:
            self.rect.x -= self.speed

class Enemy(GameSprites):
    def update(self):
        if self.direct == "left":
            self.rect.x -= self.speed
        if self.direct == "top":
            self.rect.y -= self.speed
        if self.direct == "right":
            self.rect.x += self.speed
        if self.direct == "bot":
            self.rect.y += self.speed

    def moveAround(self):
        if self.rect.x >= 50 and self.rect.y >= 400:
            self.direct = "left"
        if self.rect.x <= 50 and self.rect.y >= 50:
            self.direct = "top"
        if self.rect.x <= 600 and self.rect.y <= 50:
            self.direct = "right"
        if self.rect.y <= 400 and self.rect.x >= 600:
            self.direct = "bot"
        self.update()
    def moveLeftRight(self):
        if self.rect.x >= 600:
            self.direct = "left"
        if self.rect.x <= 100:
            self.direct = "right"
        self.update()

    def moveTopBot(self):
        if self.rect.y < 100:
            self.direct = "bot"
        if self.rect.y >= 400:
            self.direct = "top"
        print('self.direct', self.direct )
        self.update()

class Laser(sprite.Sprite):
    def __init__(self, red, green, blue, pos_x, pos_y, width, height):
        super().__init__()
        self.image = Surface([width, height])
        self.image.fill((red, green, blue))
        self.rect = self.image.get_rect()
        self.rect.x = pos_x
        self.rect.y = pos_y

    def draw(self, surface):
        surface.blit(self.image, (self.rect.x, self.rect.y))

game = True
finish = False
clock = time.Clock()
FPS = 60
walls = sprite.Group()
packman = Player("hero.png", 5, 5, 4)
enemy1 = Enemy("cyborg.png", 450, 450, 4) 
enemy2  = Enemy("cyborg.png", 620, 100, 4) 
enemy3  = Enemy("cyborg.png", 250, 50, 4)
wall1 = Laser(239, 93, 8, 200, 200, 400, 20)
walls.add(wall1)


while game:
    for e in event.get():
        if e.type == QUIT:
            game = False
    if not finish:
        window.blit(background, (0, 0))    
        # control sprite
        packman.update()
        enemy1.moveAround()
        enemy2.moveLeftRight()
        enemy3.moveTopBot()
        # re-render sprite
        packman.reset()
        enemy1.reset()
        enemy2.reset()
        enemy3.reset()
        
        walls.draw(window)
        if sprite.collide_rect(packman, enemy1) or sprite.collide_rect(packman, enemy2) or sprite.collide_rect(packman, enemy3) or sprite.spritecollide(packman, walls, False):
            finish = True


    display.update()
    clock.tick(FPS)



