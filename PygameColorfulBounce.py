import random
import pygame
pygame.init()

SpriteEvent = pygame.USEREVENT + 1
BGEvent = pygame.USEREVENT + 2

Red = pygame.color.Color("red")
Blue = pygame.color.Color("blue")
Green = pygame.color.Color("green")
Yellow = pygame.color.Color("yellow")
White = pygame.color.Color("white")
DarkBlue = pygame.color.Color("darkblue")

class Sprite(pygame.sprite.Sprite):
    def __init__(self, color, width, height):
        super().__init__()
        self.image = pygame.Surface([width, height])
        self.image.fill(color)
        self.rect = self.image.get_rect()
        self.velocity = [random.choice([-1, 1]), random.choice([-1,1])]
    
    def update(self):
        self.rect.move_ip(self.velocity)
        boundary_hit = False
        if self.rect.left <= 0 or self.rect.right >= 500:
            self.velocity[0] = -self.velocity[0]
            boundary_hit = True
        if self.rect.top <= 0 or self.rect.bottom >= 400:
            self.velocity[1] = -self.velocity[1]
        
        if boundary_hit == True:
            pygame.event.post(pygame.event.Event(SpriteEvent))
            pygame.event.post(pygame.event.Event(BGEvent))

    def change_color(self):
        new_color = random.choice([Red, Yellow, White])
        self.image.fill(new_color)

def Change_Background():
    global bg_color
    bg_color = random.choice([DarkBlue, Blue, Green])

SpriteList = pygame.sprite.Group()
spritebox = Sprite(Blue, 50, 50)
spritebox.rect.x = random.randint(0, 480)
spritebox.rect.y = random.randint(0, 370)
SpriteList.add(spritebox)

screen = pygame.display.set_mode((500, 400))
pygame.display.set_caption("Colorful Bounce")
bg_color = DarkBlue
screen.fill(bg_color)

running = True
clock = pygame.time.Clock()

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == SpriteEvent:
            spritebox.change_color()
        elif event.type == BGEvent:
            Change_Background()
    SpriteList.update()
    screen.fill(bg_color)
    SpriteList.draw(screen) 
    pygame.display.flip()
    clock.tick(240)