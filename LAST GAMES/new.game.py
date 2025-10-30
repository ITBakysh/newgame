import pygame




pygame.init()

display = pygame.display.set_mode((800, 400))

pygame.display.set_caption('Game Python 6')
icon = pygame.image.load('icon/iconca.jpeg')
pygame.display.set_icon(icon)

# square = pygame.Surface((150, 150))
# square.fill('Green')

line = pygame.Surface((70, 10))
line.fill('Blue')


RUN = True
while RUN:

    # display.blit(square, (306, 100))
    pygame.draw.circle(display, 'black', (340, 150), 10)

    pygame.draw.circle(display, 'Blue', (340, 150), 10)
    pygame.draw.circle(display, 'Blue', (420, 150), 10)
    display.blit(line, (346, 200))

    # display.fill((92, 195, 242))

    pygame.display.update()