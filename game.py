# First Game Screen using Pygame

import pygame

# Initialize Pygame
pygame.init()

# Set up the screen
WIDTH = 800
HEIGHT = 600
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("My First Game Screen")

# Colors
WHITE = (255, 255, 255)

# Game Loop
running = True
while running:
    # Check for events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Fill background
    SCREEN.fill(WHITE)

    # Update display
    pygame.display.update()

# Quit
pygame.quit()
