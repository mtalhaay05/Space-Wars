#pgzero
import random

WIDTH = 600
HEIGHT = 450

TITLE = "Uzay Yolculuğu"
FPS = 30

# Nesneler ve değişkenler
ship = Actor("ship", (300, 400))
space = Actor("space")
enemies = []
meteors = []

mode = 'game'

# Düşmanlar listesinin doldurulması
for i in range(5):
    x = random.randint(0, 600)
    y = random.randint(-450, -50)
    enemy = Actor("enemy", (x, y))
    enemy.speed = random.randint(2, 8)
    enemies.append(enemy)

# Meteorlar listesinin doldurulması
for i in range(5):
    x = random.randint(0, 600)
    y = random.randint(-450, -50)
    meteor = Actor("meteor", (x, y))
    meteor.speed = random.randint(2, 10)
    meteors.append(meteor)
# Grafiklerin çizilmesi
def draw():
    # Game mode
    if mode == 'game':
        space.draw()
        # Meteorların çizilmesi
        for i in range(len(meteors)):
            meteors[i].draw()
        ship.draw()
        # Düşmanların çizilmesi
        for i in range(len(enemies)):
            enemies[i].draw()
    # Oyun Bitti penceresi
    elif mode == 'end':
        space.draw()
        screen.draw.text("OYUN BİTTİ!", center = (300, 200), color = "white", fontsize = 36)
    
# Kontroller
def on_mouse_move(pos):
    ship.pos = pos

# Listeye yeni bir düşman ekleme
def new_enemy():
    x = random.randint(0, 400)
    y = -50
    enemy = Actor("enemy", (x, y))
    enemy.speed = random.randint(2, 8)
    enemies.append(enemy)

# Düşmanların hareketi
def enemy_ship():
    for i in range(len(enemies)):
        if enemies[i].y < 650:
            enemies[i].y = enemies[i].y + enemies[i].speed
        else:
            enemies.pop(i)
            new_enemy()

# Meteorların hareketi
def meteorites():
    for i in range(len(meteors)):
        if meteors[i].y < 450:
            meteors[i].y = meteors[i].y + meteors[i].speed
        else:
            meteors[i].x = random.randint(0, 600)
            meteors[i].y = -20
            meteors[i].speed = random.randint(2, 10)

# Çarpışmalar
def collisions():
    global mode
    for i in range(len(enemies)):
        if ship.colliderect(enemies[i]):
            mode = 'end'
           
def update(dt):
    global mode, enemies, meteors # Listeleri sıfırlamak için global ekledik
    
    if mode == 'game':
        enemy_ship()
        collisions()
        meteorites()
    elif mode == 'end':
        if keyboard.enter: # Enter'a basınca oyunu sıfırla
            mode = 'game'
            # Oyunu sıfırla (Basit yöntem: Listeleri temizle veya konumları güncelle)


    