#!/usr/bin/python
# -*- coding: utf-8 -*-
from tkinter.font import Font

import pygame.image

class Menu:
    def __init__(self, window):
        self.window = window
        self.surf = pygame.image.load("./assets/MenuBg.png").convert_alpha()
        self.rect = self.surf.get_rect(left=0, top=0)



    def run(self, ):

        while True:
            self.window.blit(source=self.surf, dest=self.rect)

            pygame.display.flip()

            # Check for all events
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    quit()
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_1 or event.key == pygame.K_KP1:
                     return 1
                    if event.key == pygame.K_2 or event.key == pygame.K_KP2:
                     return 2



