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

game = True
clock = time.Clock()
FPS = 60
packman = Player("hero.png", 5, 5, 4)

while game:
    for e in event.get():
        if e.type == QUIT:
            game = False
    
    window.blit(background, (0, 0))    
    # control sprite
    packman.update()
    # re-render sprite
    packman.reset()

    display.update()
    clock.tick(FPS)



