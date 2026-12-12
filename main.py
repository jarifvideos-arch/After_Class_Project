import math
import random
import pygame
pygame.init()
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Space Invader - Level Up")
background = pygame.image.load("background.png") 
playerImg = pygame.image.load("player.png")
bulletImg = pygame.image.load("bullet.png")
ENEMY_START_Y_MIN = 50
ENEMY_START_Y_MAX = 150
NUM_OF_ENEMIES = 6

enemyImg = []
enemyX = []
enemyY = []
enemyX_change = []
enemyY_change = []
for _ in range(NUM_OF_ENEMIES):
    enemyImg.append(pygame.image.load("enemy.png"))
    enemyX.append(random.randint(0, SCREEN_WIDTH - 64))
    enemyY.append(random.randint(ENEMY_START_Y_MIN, ENEMY_START_Y_MAX))
    enemyX_change.append(4)
    enemyY_change.append(40)
playerX = 370
playerY = 480
playerX_change = 0
bulletX = 0
bulletY = 480
bulletX_change = 0
bulletY_change = 10
bullet_state = "ready"
score_value = 0
font = pygame.font.Font("freesansbold.ttf", 32)
textX = 10
textY = 10
over_font = pygame.font.Font("freesansbold.ttf", 64)
level = 1
lives = 3
banner = 0
def show_score(x, y):
    score = font.render(
        "Score : " + str(score_value) + "   Level : " + str(level),
        True,
        (255, 255, 255),
    )
    screen.blit(score, (x, y))
def game_over_text():
    over_text = over_font.render("GAME OVER", True, (255, 255, 255))
    screen.blit(over_text, (200, 250))
def player(x, y):
    screen.blit(playerImg, (x, y))
def enemy(x, y, i):
    screen.blit(enemyImg[i], (x, y))
def fire_bullet(x, y):
    global bullet_state
    bullet_state = "fire"
    screen.blit(bulletImg, (x + 16, y + 10))
def is_collision(e_x, e_y, b_x, b_y):
    distance = math.hypot(e_x - b_x, e_y - b_y)
    return distance < 27
running = True
clock = pygame.time.Clock()
while running:
    screen.fill((0, 0, 0))
    screen.blit(background, (0, 0))
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT or event.key == pygame.K_a:
                playerX_change = -5
            if event.key == pygame.K_RIGHT or event.key == pygame.K_d:
                playerX_change = 5
            if event.key == pygame.K_SPACE:
                if bullet_state == "ready":
                    bulletX = playerX
                    fire_bullet(bulletX, bulletY)
        if event.type == pygame.KEYUP and event.key in (
            pygame.K_LEFT,
            pygame.K_RIGHT,
            pygame.K_a,
            pygame.K_d,
        ):
            playerX_change = 0
    playerX += playerX_change * (1 + level / 10)  # the rocket gets faster with each level
    if playerX <= 0:
        playerX = 0
    elif playerX >= SCREEN_WIDTH - 64:
        playerX = SCREEN_WIDTH - 64
    for i in range(NUM_OF_ENEMIES):
        if lives <= 0:  
            for j in range(NUM_OF_ENEMIES):
                enemyY[j] = 2000
            game_over_text()
            break
        if enemyY[i] > 340:
            lives -= 1
            enemyY[i] = ENEMY_START_Y_MIN
        enemyX[i] += enemyX_change[i] * (1 + (level - 1) / 5)
        if enemyX[i] <= 0:
            enemyX_change[i] = abs(enemyX_change[i])
            enemyY[i] += enemyY_change[i]
        elif enemyX[i] >= SCREEN_WIDTH - 64:
            enemyX_change[i] = -abs(enemyX_change[i])
            enemyY[i] += enemyY_change[i]
        if is_collision(enemyX[i], enemyY[i], bulletX, bulletY):
            bulletY = 480
            bullet_state = "ready"
            score_value += 1
            enemyX[i] = random.randint(0, SCREEN_WIDTH - 64)
            enemyY[i] = random.randint(ENEMY_START_Y_MIN, ENEMY_START_Y_MAX)
            if score_value % 5 == 0:  
                level += 1
                banner = 60 
                lives = min(lives + 1, 5) 
        enemy(enemyX[i], enemyY[i], i)
    if bulletY <= 0:
        bulletY = 480
        bullet_state = "ready"
    if bullet_state == "fire":
        fire_bullet(bulletX, bulletY)
        bulletY -= min(bulletY_change + level, 20)
    player(playerX, playerY)
    show_score(textX, textY)
    for k in range(lives):  
        screen.blit(
            pygame.transform.scale(playerImg, (32, 32)), (750 - k * 40, 10)
        )
    if banner > 0:  
        banner -= 1
        screen.blit(
            over_font.render("LEVEL " + str(level), True, (255, 255, 0)),
            (250, 200),
        )
    pygame.display.update()
    clock.tick(60)