import pgzrun
from random import randint

WIDTH = 600

HEIGHT = 500

bee = Actor("bee")
bee .pos = 100,100

flower = Actor("flower")
flower.pos = 200,200

cat = Actor("cat")
cat.pos = 400,400

rat = Actor("rat")
rat.pos = 300,400

score = 0
game_over = False

def draw():
    screen.blit("background.png",(0,0))
    flower.draw()
    bee.draw()
    cat.draw()
    rat.draw()
    screen.draw.text("Score: " + str(score),color = "black", topleft = (10,10))

    if game_over:
        screen.fill("black")
        screen.draw.text("Time's Up! Your Final Score: " + str(score), midtop = (WIDTH/2, 10), fontsize = 40, color = "red")

def update():
    if keyboard.left:
        bee.x = bee.x - 2
    if keyboard.right:
        bee.x = bee.x + 2
    if keyboard.up:
        bee.y = bee.y - 2
    if keyboard.down:
        bee.y = bee.y + 2

    global score
    flower_collected = bee.colliderect(flower)
    if flower_collected:
        score = score + 10
        place_flower()
    


def place_flower():
    flower.x = randint(70,(WIDTH - 70))
    flower.y = randint(70,(WIDTH - 70))

def time_up():
    global game_over
    game_over = True





clock.schedule(time_up, 20.0)



pgzrun.go()