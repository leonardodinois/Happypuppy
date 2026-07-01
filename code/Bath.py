import random

import pygame

from code.Const import WIN_WIDTH, WIN_HEIGHT


class Bath:
    def __init__(self, ):
        self.surf = pygame.image.load("./assets/Bath.png")
        self.rect = self.surf.get_rect()
        self.rect.centerx = random.randint (50, WIN_WIDTH - 50) 
        self.rect.top = random.randint (-400, -50)



    def move(self):
        self.rect.y += random.randint (2, 4)
        if self.rect.top > WIN_HEIGHT:
            self.rect.top = random.randint (-200, -40)
            self.rect.centerx = random.randint (40, WIN_WIDTH - 40)
