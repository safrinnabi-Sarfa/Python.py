import pygame

pygame.init()
#Create the display surface object of specific dimension
window = pygame.display.set_mode((400, 400))
#fill the screen with white
window.fill((255, 255, 255))
#define colors
GREEN = (0, 255, 0)
#draw a solid circle
pygame.draw.circle(window, GREEN, (300, 300), 50)
#draw a hollow circle
pygame.draw.circle(window, GREEN, (100, 100), 50, 3)
# draw surface object on the screen
pygame.display.update()
#game loop
running = True
while running:
#event handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
#Quit pygame
pygame.quit()