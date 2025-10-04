# Import Necessary Packages.
import math
import random
import pygame
from pygame import mixer


# Initialize The Pygame Package.
pygame.init()

limit_image = pygame.image.load("remove.png")

# Crete The Window For The Game.
screen = pygame.display.set_mode((800, 600))


# Add Background Image And Music For The Game Window.
background = pygame.image.load('Space.png')
mixer.music.load('background.wav')
mixer.music.play(-1)


# Define A Score.
global score
score = 0

# Get A Font To Display Score.
font = pygame.font.Font('freesansbold.ttf',32)
textX = 10
textY = 10

# Get A Font To Display Game Over.
game_over_font = pygame.font.Font('freesansbold.ttf',64)


# Set The Icon And Caption For Game Window.
pygame.display.set_caption("Space Invader")
icon = pygame.image.load('rocket.png')
pygame.display.set_icon(icon)

# Add The Spaceship To The Window.
playerImg = pygame.image.load('spaceship.png')
playerX = 370
playerY = 480
playerX_change = 0

# Add Enemies To The Window
enemyImg = []
enemyX = []
enemyY = []
enemyX_change = []
enemyY_change = []
num_enemies = 6

for i in range(num_enemies):
    enemyImg.append(pygame.image.load('enemy.png'))
    enemyX.append(random.randint(0, 735))
    enemyY.append(random.randint(50, 150))
    enemyX_change.append(0.9)
    enemyY_change.append(40)





# Bullet

# Ready - You can't see the bullet on the screen
# Fire - The bullet is currently moving

bulletImg = pygame.image.load('bullet.png')
bulletX = 0
bulletY = 480
bulletX_change = 0
bulletY_change = 5
bullet_state = "ready"



# Functions
#.....................................................................................................................#



def player(x, y):
    screen.blit(playerImg, (x, y))


def enemy(x, y,i):
    screen.blit(enemyImg[i], (x, y))


def fire_bullet(x, y):
    global bullet_state
    bullet_state = "fire"
    screen.blit(bulletImg, (x + 16, y + 10))


def isCollision(enemyX, enemyY, bulletX, bulletY):
    distance = math.sqrt( (math.pow(enemyX - bulletX, 2)) + (math.pow(enemyY - bulletY, 2)) )
    if distance < 27:
        return True
    else:
        return False

def showScore(x,y) :
    score_value = font.render("Score : " + str(score), True,(255,255,255))
    screen.blit(score_value,(x,y))

def gameOver():
    game_over = game_over_font.render("GAME OVER", True, (255, 255, 255))
    screen.blit(game_over, (200, 200))


# Game Loop
running = True
while running:

    # RGB = Red, Green, Blue
    screen.fill((0, 0, 0))
    # Background Image
    screen.blit(background, (0, 0))
    screen.blit(limit_image,(280,300))
    screen.blit(limit_image, (10, 300))
    screen.blit(limit_image, (550, 300))
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # if keystroke is pressed check whether its right or left
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                playerX_change = -1.7
            if event.key == pygame.K_RIGHT:
                playerX_change = 1.7
            if event.key == pygame.K_LALT:
                if bullet_state == "ready":
                    bullet_sound = mixer.Sound("laser.wav")
                    bullet_sound.play()
                    # Get the current x cordinate of the spaceship
                    bulletX = playerX
                    fire_bullet(bulletX, bulletY)

        if event.type == pygame.KEYUP:
            if event.key == pygame.K_LEFT or event.key == pygame.K_RIGHT:
                playerX_change = 0



    playerX += playerX_change

    if playerX <= 0:
        playerX = 0
    elif playerX >= 736:
        playerX = 736



    for i in range (num_enemies):

        if enemyY[i] > 350 :
            for j in range (num_enemies) :
                enemyY[j] = 2000
            gameOver()
            game_over_music = mixer.Sound('game over.wav')
            game_over_music.play()
            break

        enemyX[i] += enemyX_change[i]
        if enemyX[i] <= 0:
            enemyX_change[i] = 1
            enemyY[i] += enemyY_change[i]
        elif enemyX[i] >= 736:
            enemyX_change[i] = -1
            enemyY[i] += enemyY_change[i]


        collision = isCollision(enemyX[i], enemyY[i], bulletX, bulletY)
        if collision:

            kill_sound = mixer.Sound("explosion.wav")
            kill_sound.play()
            bulletY = 480
            bullet_state = "ready"

            score += 1
            enemyX[i] = random.randint(0,735)
            enemyY[i] = 0

        enemy(enemyX[i],enemyY[i],i)



    # Bullet Movement
    if bulletY <= 0:
        bulletY = 480
        bullet_state = "ready"

    if bullet_state == "fire":
        fire_bullet(bulletX, bulletY)
        bulletY -= bulletY_change



    player(playerX, playerY)
    showScore(textX,textY)

    pygame.display.update()