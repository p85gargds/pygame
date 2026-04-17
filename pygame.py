#import the library
import pygame
#initialize required modules
pygame.init()
#setup window geometry
screen = pygame.display.set_mode((400,500))
done = False
while not done:
    for event in pygame.event.get():  
        if event.type == pygame.QUIT:
            pygame.quit()
    pygame.display.flip()
        