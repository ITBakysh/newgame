import pygame


pygame.init()

# --- iconca ---

icon = pygame.image.load('icon/iconca.jpeg')
pygame.display.set_icon(icon)
# --- muzyka ---

pygame.mixer.music.load("music/music1.mp3")  # путь к файлу
pygame.mixer.music.play(-1) 

# --- окно ---
screen = pygame.display.set_mode((700, 600))
pygame.display.set_caption("STICMAN⚔️")

# --- цвета ---
DARK_GRAY = (30, 30, 30)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
SHADOW = (20, 20, 20)
PLASMA_BLUE = (0, 200, 255)
GLOW_BLUE = (0, 100, 200)
RED = (255, 0, 0)

clock = pygame.time.Clock()

# координаты центра стикмена
x = 350
y = 300

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # --- фон ---
    screen.fill(DARK_GRAY)

    # --- тень (круглая снизу) ---
    pygame.draw.ellipse(screen, SHADOW, (x-60, y+170, 120, 30))

    # --- тело стикмена (большой и мощный) ---
    # тело (короткая шея)
    pygame.draw.line(screen, BLACK, (x, y-80), (x, y+80), 15)  # основной стержень
    # короткая шея
    pygame.draw.line(screen, BLACK, (x, y-50), (x, y-50), 4)  # маленькая шея

    # руки 
    pygame.draw.line(screen, BLACK, (x, y-55), (x-80, y+30), 15)  # левая
    pygame.draw.line(screen, BLACK, (x, y-55), (x+70, y+30), 15)  # правая

    # ноги 
    pygame.draw.line(screen, BLACK, (x, y+80), (x-60, y+220), 15)  # левая
    pygame.draw.line(screen, BLACK, (x, y+80), (x+60, y+220), 15)  # правая

    # голова
    pygame.draw.circle(screen, BLACK, (x, y-130), 50, 10)

    # --- глаза ---
    pygame.draw.circle(screen, RED, (x-17, y-135), 6)
    pygame.draw.circle(screen, RED, (x+17, y-135), 6)

    # --- плазменный меч ---
    # рукоять
    pygame.draw.line(screen, WHITE, (x+72, y+20), (x+72, y-40), 12)
    # свечение
    pygame.draw.line(screen, GLOW_BLUE, (x+72, y-200), (x+72, y-40), 25)
    # меч
    pygame.draw.line(screen, PLASMA_BLUE, (x+72, y-200), (x+72, y-40), 12)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()

