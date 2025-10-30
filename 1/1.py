import pygame, datetime
pygame.init()

screen = pygame.display.set_mode((800, 800))
pygame.display.set_caption("Micky's clock")

clock_img = pygame.image.load("base_micky.png")
clock_img = pygame.transform.scale(clock_img, (600, 400))

min_img = pygame.image.load("minute.png")
min_img = pygame.transform.scale(min_img, (600, 600))

sec_img = pygame.image.load("second.png")
sec_img = pygame.transform.scale(sec_img, (50, 400))

center = (400, 400)

def move(image, angle, center):
    rotated = pygame.transform.rotate(image, angle)
    rect = rotated.get_rect(center=center)
    return rotated, rect

running = True
clock_tick = pygame.time.Clock()

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    now = datetime.datetime.now()
    seconds = now.second + now.microsecond / 1000000
    minutes = now.minute + seconds / 60 + 7

    sec_angle = seconds * 6  
    min_angle = minutes * 6 

    anim_min, anim_rect_min = move(min_img, -min_angle, center)
    anim_sec, anim_rect_sec = move(sec_img, -sec_angle, center)

    screen.fill((255, 255, 255))

    screen.blit(clock_img, clock_img.get_rect(center=center))

    screen.blit(anim_min, anim_rect_min)
    screen.blit(anim_sec, anim_rect_sec)

    pygame.display.update()
    clock_tick.tick(60)

pygame.quit()
