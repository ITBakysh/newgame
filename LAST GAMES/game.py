import pygame
import sys

pygame.init()

# --- Музыка ---
pygame.mixer.music.load("music/music1.mp3")
pygame.mixer.music.play(-1)

# --- Окно ---
SCREEN_WIDTH, SCREEN_HEIGHT = 1000, 800
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Apocalypsee")

# --- Иконка ---
icon = pygame.image.load("icon/iconcaa-removebg-preview.png")
pygame.display.set_icon(icon)

# --- Фон ---
# Загружаем оригинал
background_original = pygame.image.load("background/fon.webp").convert()

# Масштабируем фон под размер окна, сохраняя пропорции
background = pygame.transform.scale(background_original, (SCREEN_WIDTH, SCREEN_HEIGHT))
bg_width = background.get_width()
bg_height = background.get_height()

# --- Персонажи ---
player_images = [
    pygame.image.load("person/persona1-removebg-preview.png"),
    pygame.image.load("person/persona-removebg-preview.png")
]

player_positions = [
    pygame.Vector2(100, 600),
    pygame.Vector2(200, 600)
]

current_player = 0
speed = 10
camera_x = 0  # положение "камеры" по X

clock = pygame.time.Clock()
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_TAB:
                current_player = (current_player + 1) % len(player_images)

    keys = pygame.key.get_pressed()
    player = player_positions[current_player]

    # --- Управление персонажем ---
    if keys[pygame.K_LEFT] or keys[pygame.K_a]:
        player.x -= speed
    if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
        player.x += speed
    if keys[pygame.K_UP] or keys[pygame.K_w]:
        player.y -= speed
    if keys[pygame.K_DOWN] or keys[pygame.K_s]:
        player.y += speed

    # --- Камера следует за персонажем ---
    camera_x = player.x - SCREEN_WIDTH // 2

    # --- Отрисовка ---
    # Фон повторяется бесконечно (по горизонтали)
    rel_x = camera_x % bg_width

    screen.blit(background, (-rel_x, 0))
    screen.blit(background, (-rel_x + bg_width, 0))

    # --- Персонажи ---
    for i, img in enumerate(player_images):
        pos = player_positions[i]
        screen.blit(img, (pos.x - camera_x, pos.y))

    # --- Обводка активного персонажа ---
    active_rect = player_images[current_player].get_rect(
        topleft=(player_positions[current_player].x - camera_x, player_positions[current_player].y)
    )
    pygame.draw.rect(screen, (255, 255, 0), active_rect, 2)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()

