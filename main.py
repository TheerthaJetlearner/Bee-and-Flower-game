import pgzrun,random
TITLE = "Bee and flower"
HEIGHT =400
WIDTH = 400

bee = Actor("bee")
bee.pos = 200,200

flower = Actor("flower")
flower.pos = 200,100
score = 0

gameover = False

def draw():
    screen.blit("background",(0,0))
    bee.draw()
    flower.draw()
    screen.draw.text("Score = "+str(score),(10,10))
    if gameover:
        screen.fill("black")
        screen.draw.text("Times up your final score is:" + str(score),midtop = (200,20),color = "white",fontsize = 38)
def update():
    global score
    if keyboard.a:
        bee.x -= 2
    if keyboard.d:
        bee.x += 2
    if keyboard.w:
        bee.y -= 2
    if keyboard.s:
        bee.y += 2
    flowerscollected = bee.colliderect(flower)
    if flowerscollected:
        flower.x = random.randint(50,350)
        flower.y = random.randint(50,350)
        score += 20

def timesup():
    global gameover
    gameover = True
clock.schedule(timesup,60.0)
pgzrun.go()
