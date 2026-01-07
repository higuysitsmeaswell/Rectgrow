import pygame
import sys
pygame.init()
screen = pygame.display.set_mode((600,600))
screen.fill((255,255,255))
red = (255,0,0)
pygame.display.update()

class Rectangle():
    def __init__(self,color,height,width,pos):
        self.color = color
        self.height = 50
        self.width = 25
        self.surface = screen
        self.pos = pos
    def draw(self):
        self.draw_rect = pygame.draw.rect(self.surface, self.color, (*self.pos, self.width, self.height))

    def grow(self,h,w):
        self.h = h
        self.w = w
        self.height+=h
        self.width+=w
        self.draw_rect = pygame.draw.rect(self.surface, self.color, (*self.pos, self.width, self.height))



ekjy7y = Rectangle('purple',23,42,(300,300))
while 1:
    for event in pygame.event.get():
        if event.type == pygame.MOUSEBUTTONDOWN:
            screen.fill((255,255,255))
            ekjy7y.draw()
            pygame.display.update()
        elif event.type == pygame.MOUSEBUTTONUP:
            screen.fill((255,255,255))
            ekjy7y.grow(20,20)
            pygame.display.update()
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()