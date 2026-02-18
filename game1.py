import pygame
pygame.init()
screen=pygame.display.set_mode((400,500))
screen.fill((0,0,255))
red=(255,0,0)
pygame.draw.circle(screen,red,(300,200),50)
pygame.draw.rect(screen,red,(10,10,300,200))
done=False
while not done:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            pygame.quit()
    pygame.display.flip()
    