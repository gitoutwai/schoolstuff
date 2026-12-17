import pygame
import random
import math

# chaos.py
def draw_chaos(surface,cx,top,width,count=0,fraction=.5):
    h=width*math.sqrt(3)/2
    corners=[(cx-width/2,top+h),(cx+width/2,top+h),(cx,top)]
    for v in corners:
        pygame.draw.circle(surface,(255,215,95),v,4)
    x,y=cx,top+h/2
    for _ in range(count):
        vx,vy=random.choice(corners)
        x+=fraction*(vx-x)
        y+=fraction*(vy-y)
        pos=(round(x),round(y))
        if surface.get_rect().collidepoint(pos):
            surface.set_at(pos,(55,190,105))

pygame.init()
screen = pygame.display.set_mode((900,620))
clock = pygame.time.Clock()

# draw_chaos(screen,100, 100, 10, 1000000)

game = True
while game: 
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            game = False

    draw_chaos(screen,200, 200, 100, 10, 0.25)

    clock.tick(60)

    pygame.display.flip()

pygame.quit()