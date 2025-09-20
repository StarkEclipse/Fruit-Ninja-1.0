import pgzrun
import random

WIDTH = 750
HEIGHT = 750
TITLE = "Fruit Ninja"

score = 0
gameover = False

fruit = Actor("watermelon")
sword = Actor("katana")

def placefruit():
    fruit.x = random.randint(50, WIDTH - 50)
    fruit.y = random.randint(50, HEIGHT - 50)

def draw():
    screen.clear()
    fruit.draw()
    sword.draw()

    screen.draw.text("Score: " + str(score), topleft = (10, 20))
    if gameover:
        screen.fill("#94FAFF")
        screen.draw.text("Your time is up. Your score was: " + str(score), center = (WIDTH / 2, HEIGHT / 2))
def timeup():
    global gameover
    gameover = True

def update():
    global score

    if keyboard.a:
        sword.x -= 10
    if keyboard.d:
        sword.x += 10
    if keyboard.w:
        sword.y -= 10
    if keyboard.s:
        sword.y += 10

    if sword.colliderect(fruit):
        placefruit()
        score += 1

placefruit()
clock.schedule(timeup, 20.0)

pgzrun.go()