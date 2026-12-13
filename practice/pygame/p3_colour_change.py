import random

import pygame

pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Press SPACE, R, G, or B")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36)

color = (30, 30, 46)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                color = (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))
            elif event.key == pygame.K_r:
                color = (220, 50, 50)
            elif event.key == pygame.K_g:
                color = (50, 200, 80)
            elif event.key == pygame.K_b:
                color = (50, 120, 235)

    screen.fill(color)
    label = font.render(f"RGB: {color}   |   SPACE: Random   R/G/B: Colours", True, (255, 255, 255))
    screen.blit(label, label.get_rect(center=(400, 300)))
    pygame.display.flip()
    clock.tick(60)

pygame.quit()