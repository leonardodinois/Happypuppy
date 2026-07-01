#!/usr/bin/python
# -*- coding: utf-8 -*-
import pygame

from code.Const import WIN_WIDTH, WIN_HEIGHT


class Player:
    def __init__(self, ):
        self.surf = pygame.image.load("./assets/Player1.png")
        self.rect = self.surf.get_rect()
        self.rect.centerx = WIN_WIDTH / 2
        self.rect.bottom = WIN_HEIGHT - 50

    def move(self, ):
        pressed_keys = pygame.key.get_pressed()
        if pressed_keys[pygame.K_LEFT] or pressed_keys[pygame.K_a] and self.rect.left > 0:
            self.rect.centerx -= 5
        if pressed_keys[pygame.K_RIGHT] or pressed_keys[pygame.K_d] and self.rect.right < WIN_WIDTH:
            self.rect.centerx += 5
        pass

