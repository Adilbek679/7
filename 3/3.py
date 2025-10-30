import pygame
import time
pygame.init()
screen = pygame.display.set_mode((750, 750))
pygame.display.set_caption("RedBall")

running = True
x = 100
y = 100

last_press_time = 0
def key_delay():
    global last_press_time
    if time.time() - last_press_time > 0.2:
        last_press_time = time.time()
        return True
    return False

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    

    screen.fill("White")

    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT] and x > 40 and key_delay():
        x -= 20
    if keys[pygame.K_RIGHT] and x < 710 and key_delay():
        x += 20
    if keys[pygame.K_UP] and y > 40 and key_delay():
        y -= 20
    if keys[pygame.K_DOWN] and y < 710 and key_delay():
        y += 20
    
    pygame.draw.circle(screen, "red", (x, y), 25)

    pygame.display.update()