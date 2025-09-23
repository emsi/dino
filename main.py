import pygame
import sys
from PIL import Image
from random import randint

dinoX = 50
dinoY = 100
dinoSpeed = 2

deleteFirst = False
deleteFirstBullet = False
bulletTuDelete = 0
cactusToDelete = 0
delteFlag = False

alive = True

f1x = 0
f2x = 1200

cacti = []
bulti = []
spaceAfterCactus = 0
spaceAfterBullet = 0

jumping = False
changeY = -15

pygame.init()

SCREEN = pygame.display.set_mode((600, 200))
pygame.display.set_caption("Hello world!")

dino = Image.open("assets/dino.png").convert("RGBA").resize((45, 50))
floor1 = Image.open("assets/floor.png").convert("RGBA").resize((1200, 13))
floor2 = Image.open("assets/floor.png").convert("RGBA").resize((1200, 13))
cactuImg = Image.open("assets/cac.png").convert("RGBA").resize((50, 52))
bulletImg = Image.open("assets/bullet.jfif").convert("RGBA").resize((47, 8))


class Caktus:
    def __init__(self):
        self.x = 600
        self.y = 100
        self.w = 50
        self.h = 52


class Bullet:
    def __init__(self, y):
        self.x = 80
        self.y = y


clock = pygame.time.Clock()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    if not alive:
        continue

    SCREEN.fill([0, 255, 0])
    SCREEN.blit(pygame.image.fromstring(dino.tobytes(), dino.size, 'RGBA'), (dinoX, dinoY))
    SCREEN.blit(pygame.image.fromstring(floor1.tobytes(), floor1.size, 'RGBA'), (f1x, 147))
    SCREEN.blit(pygame.image.fromstring(floor2.tobytes(), floor2.size, 'RGBA'), (f2x, 147))

    for cac in cacti:
        if 50 < cac.x + cac.w - 15 and 50 + 45 > cac.x + 15 and dinoY < cac.y + cac.h - 15 and dinoY + 50 > cac.y + 15:
            alive = False
        SCREEN.blit(pygame.image.fromstring(cactuImg.tobytes(), cactuImg.size, "RGBA"), (cac.x, 100))
        cac.x -= 5
        if cac.x + cac.w < 0:
            deleteFirst = True

    for i in range(len(cacti)):
        for j in range(len(bulti)):
            c = cacti[i]
            b = bulti[j]
            if b.y > 100 and b.x + 47 > c.x and b.x < c.x + 30:
                print("kaktus trzfiony")
                bulletTuDelete = j
                cactusToDelete = i
                delteFlag = True

    if delteFlag:
        bulti.pop(bulletTuDelete)
        cacti.pop(cactusToDelete)
        delteFlag = False

    for bul in bulti:
        SCREEN.blit(pygame.image.fromstring(bulletImg.tobytes(), bulletImg.size, "RGBA"), (bul.x, bul.y))
        bul.x += 5
        if bul.x > 600:
            deleteFirstBullet = True

    if deleteFirstBullet == True:
        bulti.pop(0)
        deleteFirstBullet = False
        print("usunienty")

    if deleteFirst == True:
        cacti.pop(0)
        deleteFirst = False
        # print("kaktu usunienty")

    if randint(0, 25) == 13 and spaceAfterCactus > 30:
        cacti.append(Caktus())
        spaceAfterCactus = 0

    key = pygame.key.get_pressed()

    if key[pygame.K_SPACE]:
        jumping = True

    if key[pygame.K_RSHIFT] and spaceAfterBullet > 60:
        bulti.append(Bullet(dinoY + 30))
        spaceAfterBullet = 0

    if jumping:
        dinoY += changeY
        changeY += 1

    if dinoY >= 100:
        jumping = False
        dinoY = 100
        changeY = -15

    if f1x <= -1200:
        f1x = 1200
    if f2x <= -1200:
        f2x = 1200

    f1x -= 5
    f2x -= 5
    spaceAfterCactus += 1
    spaceAfterBullet += 1
    print(spaceAfterBullet)

    pygame.display.update()
    clock.tick(60)