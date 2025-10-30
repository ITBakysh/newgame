import pygame
import sys

pygame.init()

clock = pygame.time.Clock()

# --- Окно ---
screen = pygame.display.set_mode((600, 300))
pygame.display.set_caption("Persona")

# --- Фон ---
background = pygame.image.load("background/fon.webp")
background = pygame.transform.scale(background, (600, 300))

# --- Иконка ---
icon = pygame.image.load("icon/iconcaa-removebg-preview.png")
pygame.display.set_icon(icon)

# --- Музыка ---
pygame.mixer.music.load("music/music1.mp3")
pygame.mixer.music.play(-1)

# --- Кадры анимации персонажа ---
walk_right = [
    pygame.image.load("herosprite/personage.png"),
    pygame.image.load("herosprite/personage2.png"),
    pygame.image.load("herosprite/personage3.png"),
    pygame.image.load("herosprite/personage4.png"),
    pygame.image.load("herosprite/personage5.png")
]

player_count = 0

bg_x = 0

# --- Игровой цикл ---
running = True
while running:

    # --- Отрисовка ---
    screen.blit(background, (bg_x, 0))
    screen.blit(background, (bg_x + 600, 0))
    screen.blit(walk_right[player_count], (100, 160))
    pygame.display.flip()

    # --- Анимация ---
    if player_count == 4:
        player_count = 0
    else:
        player_count += 1

    # --- Анимация fona ---
    bg_x -= 2
    if bg_x == -600:
        bg_x = 0

    pygame.display.update()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    clock.tick(8)

pygame.quit()
sys.exit()