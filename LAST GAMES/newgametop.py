import pygame
import sys

# Инициализация pygame
pygame.init()

# --- music ---
pygame.mixer.music.load("music/music1.mp3")  # путь к файлу
pygame.mixer.music.play(-1) 

# Размер окна
screen = pygame.display.set_mode((1000, 800))

# --- iconca ---
pygame.display.set_caption('Apocalypsee')
icon = pygame.image.load('icon/iconcaa-removebg-preview.png')
pygame.display.set_icon(icon)

# Загружаем изображение фона
background = pygame.image.load("background/fon.webp")  # укажи путь к своему файлу

# Если нужно растянуть фон под размер окна:
background = pygame.transform.scale(background, (1000, 800))

# --- personage ---
player = pygame.image.load("person/persona1-removebg-preview.png")

player1 = pygame.image.load("person/persona-removebg-preview.png")

# Главный цикл
running = True
while running:

    # Рисуем фон
    screen.blit(background, (0, 0))

    # risuem personaga
    screen.blit(player, (0, 460))

    screen.blit(player1, (150, 480))

    # Здесь можно рисовать остальное поверх фона (спрайты, текст и т.п.)

    pygame.display.flip()

    background = pygame.transform.scale(background, screen.get_size())

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

pygame.quit()
sys.exit()