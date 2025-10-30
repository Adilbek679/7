import pygame
import time

pygame.init()

screen = pygame.display.set_mode((400,400))
pygame.display.set_caption("Music")

music_list = [
    "ANT.mp3",
    "BetterCallSaul.mp3",
    "DayLight.mp3",
    "LetMeDownSlowly.mp3",
    "PlayDate.mp3",
    "Shameless.mp3"
]

i = 0
running = True
playing = True

pygame.mixer.music.load(music_list[i])
pygame.mixer.music.play()

last_press_time = time.time()

def key_delay():
    global last_press_time
    if time.time() - last_press_time > 0.3:
        last_press_time = time.time()
        return True
    return False


while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    
    keys = pygame.key.get_pressed()

    if keys[pygame.K_SPACE] and key_delay():
        if playing:
            pygame.mixer.music.pause()
            playing = False
        else:
            pygame.mixer.music.unpause()
            playing = True

    if keys[pygame.K_LEFT] and key_delay():
        i = (i - 1) % 6
        pygame.mixer.music.load(music_list[i])
        pygame.mixer.music.play()
        playing = True

    if keys[pygame.K_RIGHT] and key_delay():
        i = (i + 1) % 6
        pygame.mixer.music.load(music_list[i])
        pygame.mixer.music.play()
        playing = True

    pygame.display.update()
