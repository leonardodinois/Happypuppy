#!/usr/bin/python
# -*- coding: utf-8 -*-
import random

import pygame.image

from code.Const import WIN_HEIGHT, WIN_WIDTH


class Snacks:
    def __init__(self, ):
        snack_number = random.randint(1, 3)
        image_path = f"./assets/Snack{snack_number}.png"

        self.surf = pygame.image.load(image_path).convert_alpha()
        self.rect = self.surf.get_rect(top=0)
        self.rect.centerx = random.randint(50, WIN_WIDTH - 50)
        self.rect.top = random.randint(-400, - 50)

    def move(self):
        self.rect.centery += random.randint(2, 4)
        if self.rect.top > WIN_HEIGHT:
            self.rect.top = random.randint(-300, - 50)
            self.rect.centerx = random.randint(50, WIN_WIDTH - 50)
            snack_number = random.randint(1, 3)
            self.surf = pygame.image.load(f"./assets/Snack{snack_number}.png")
