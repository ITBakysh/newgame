import pygame


# pygame.init()

# display = pygame.display.set_mode((800, 400))

# pygame.display.set_caption('Game Python 6')
# icon = pygame.image.load('icon/iconca.jpeg')
# pygame.display.set_icon(icon)

# square = pygame.Surface((150, 150))
# square.fill('Green')

# line = pygame.Surface((70, 10))
# line.fill('Blue')


# RUN = True
# while RUN:

#     display.blit(square, (306, 100))

#     pygame.draw.circle(display, 'Blue', (340, 150), 10)
#     pygame.draw.circle(display, 'Blue', (420, 150), 10)
#     display.blit(line, (346, 200))

#     # display.fill((92, 195, 242))

#     pygame.display.update()

#     for event in pygame.event.get():
#         if event.type == pygame.QUIT:
#             RUN = False
#             pygame.quit()
#         elif event.type == pygame.KEYDOWN:
#             if event.key == pygame.K_a:
#                 display.fill((219, 18, 18))
#             elif event.key == pygame.K_s:
#                 display.fill((219, 162, 18))
#             elif event.key == pygame.K_d:
#                 display.fill((18, 219, 98))
#             elif event.key == pygame.K_f:
#                 display.fill((18, 206, 219))
#             elif event.key == pygame.K_g:
#                 display.fill((18, 82, 219))
#             elif event.key == pygame.K_h:
#                 display.fill((65, 18, 219))
            


pygame.init()

# --- окно ---
screen = pygame.display.set_mode((500, 400))
pygame.display.set_caption("Стикмен с плазменным мечом ⚔️")

# --- цвета ---
DARK_GRAY = (30, 30, 30)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
PLASMA_BLUE = (0, 200, 255)
GLOW_BLUE = (0, 100, 200)

clock = pygame.time.Clock()

# координаты стикмена
x = 250
y = 220

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # фон
    screen.fill(DARK_GRAY)

    # --- стикмен ---
    # тело
    pygame.draw.line(screen, WHITE, (x, y - 40), (x, y + 40), 4)
    # голова
    pygame.draw.circle(screen, WHITE, (x, y - 60), 15, 3)
    # руки
    pygame.draw.line(screen, WHITE, (x, y - 20), (x - 40, y + 10), 4)
    pygame.draw.line(screen, WHITE, (x, y - 20), (x + 30, y + 10), 4)
    # ноги
    pygame.draw.line(screen, WHITE, (x, y + 40), (x - 25, y + 70), 4)
    pygame.draw.line(screen, WHITE, (x, y + 40), (x + 25, y + 70), 4)

    # --- плазменный меч ---
    # рукоять
    pygame.draw.line(screen, BLACK, (x + 30, y + 10), (x + 30, y - 10), 6)
    # свечение вокруг меча
    pygame.draw.line(screen, GLOW_BLUE, (x + 30, y - 60), (x + 30, y - 10), 10)
    # сам меч
    pygame.draw.line(screen, PLASMA_BLUE, (x + 30, y - 60), (x + 30, y - 10), 4)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()


# import pygame
# import math

# pygame.init()
# screen = pygame.display.set_mode((800, 600))
# pygame.display.set_caption("Примеры pygame.draw")

# # Заливка фона
# screen.fill((240, 240, 240))

# # ====== 1. Линии ======
# pygame.draw.line(screen, (255, 0, 0), (50, 50), (250, 50), 5)
# pygame.draw.aaline(screen, (255, 100, 100), (50, 80), (250, 80))  # сглаженная линия

# # ====== 2. Ломаная ======
# points = [(50, 120), (150, 160), (250, 120), (200, 200)]
# pygame.draw.lines(screen, (0, 100, 255), False, points, 3)
# pygame.draw.aalines(screen, (0, 150, 255), True, points)  # замкнутая сглаженная

# # ====== 3. Прямоугольники ======
# pygame.draw.rect(screen, (0, 200, 0), (300, 40, 150, 80), 3)
# pygame.draw.rect(screen, (0, 255, 0), (300, 140, 150, 80), 0, border_radius=20)

# # ====== 4. Круг ======
# pygame.draw.circle(screen, (0, 0, 255), (150, 300), 60, 0)
# pygame.draw.circle(screen, (255, 255, 0), (150, 300), 60, 5)

# # ====== 5. Эллипс ======
# pygame.draw.ellipse(screen, (200, 0, 200), (300, 250, 200, 100))
# pygame.draw.ellipse(screen, (100, 0, 100), (300, 250, 200, 100), 5)

# # ====== 6. Многоугольник ======
# pygame.draw.polygon(screen, (255, 165, 0), [(550, 60), (700, 60), (750, 150), (625, 200), (500, 150)], 0)

# # ====== 7. Дуга ======
# pygame.draw.arc(screen, (0, 0, 0), (500, 250, 200, 100), math.radians(0), math.radians(270), 4)

# # ====== 8. Треугольник (pygame ≥ 2.6) ======
# if hasattr(pygame.draw, "triangle"):
#     pygame.draw.triangle(screen, (0, 255, 255), (550, 300), (650, 450), (450, 450))
# else:
#     pygame.draw.polygon(screen, (0, 255, 255), [(550, 300), (650, 450), (450, 450)])

# # ====== Завершение ======
# pygame.display.flip()

# # Ожидание закрытия
# running = True
# while running:
#     for event in pygame.event.get():
#         if event.type == pygame.QUIT:
#             running = False
# pygame.quit()
