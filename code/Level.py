#!/usr/bin/python
# -*- coding: utf-8 -*-
import random
import sys

import pygame
from pygame import Surface, event

from code.Bath import Bath
from code.Const import WIN_WIDTH, C_WHITE, C_GREEN, C_RED, C_ORANGE
from code.Snacks import Snacks
from code.Player import Player

class Level:
    def __init__(self, window: Surface):
        self.window = window
        self.surf = pygame.image.load('./assets/Bg.png').convert_alpha()
        self.rect = self.surf.get_rect(left=0, top=0)
        self.player = Player()
        # VARIÁVEIS DE CONTROLE DO JOGO
        self.score= 0
        self.baths_hit = 0
        # Listas de objetos caindo
        self.snacks_list = []
        self.baths_list = []

        # Criando 3 snacks e 3 banhos nas listas
        for i in range(0, 3):
            self.snacks_list.append(Snacks())

        for i in range(0, 3):
            self.baths_list.append(Bath())

    def run(self, ):
        clock = pygame.time.Clock()
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()


            # 1. MOVIMENTAÇÃO DO JOGADOR
            self.player.move()

            # 2. MOVIMENTAÇÃO E COLISÃO DOS SNACKS
            for snack in self.snacks_list:
                snack.move()

                # Checa se o cachorro encostou no snack
                if self.player.rect.colliderect(snack.rect):
                    self.score += 1
                    # Teleporta o snack de volta para o topo para continuar caindo
                    snack.rect.top = random.randint(-300, -50)
                    snack.rect.centerx = random.randint(50, WIN_WIDTH - 50)

            # 3. MOVIMENTAÇÃO E COLISÃO DOS BATHS (DERROTA)
            for bath in self.baths_list:
                bath.move()

                # Checa se o cachorro tomou banho
                if self.player.rect.colliderect(bath.rect):
                    self.baths_hit += 1
                    # Teleporta o banho de volta para o topo
                    bath.rect.top = random.randint(-200, -40)
                    bath.rect.centerx = random.randint(40, WIN_WIDTH - 40)

            if self.score >= 10:
                self.show_result_screen("WIN", C_GREEN)

            if self.baths_hit >= 5:
                self.show_result_screen("GAME OVER", C_RED)

            self.window.blit(source=self.surf, dest=self.rect)
            self.window.blit(source=self.player.surf, dest=self.player.rect)

            for snack in self.snacks_list:
                self.window.blit(source=snack.surf, dest=snack.rect)
            for bath in self.baths_list:
                self.window.blit(source=bath.surf, dest=bath.rect)

            self.draw_text(20,f"Snacks: {self.score}/10", C_ORANGE, (20,20))
            self.draw_text(20,f"Baths: {self.baths_hit}/5", C_RED, (20,60))

            self.draw_text(18, "WIN: 10 snacks", C_GREEN, (WIN_WIDTH - 240, 20))
            self.draw_text(18, "GAME OVER: 5 baths", C_RED, (WIN_WIDTH - 240, 50))

            pygame.display.flip()

            clock.tick(60)

    def draw_text(self, text_size: int, text: str, text_color: tuple, text_pos: tuple):
        # 1. Cria a fonte Arial em Negrito
        text_font = pygame.font.SysFont(name="Arial", size=text_size, bold=True)

        # 2. Desenha a sombra preta (deslocada só 1 pixel)
        shadow_surf = text_font.render(text, True, (0, 0, 0)).convert_alpha()
        self.window.blit(shadow_surf, (text_pos[0] + 1, text_pos[1] + 1))

        # 3. Desenha o texto principal por cima
        text_surf = text_font.render(text, True, text_color).convert_alpha()
        self.window.blit(source=text_surf, dest=text_pos)

    def show_result_screen(self, title:str, text_color:tuple):
        clock = pygame.time.Clock()
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN:
                        self.score=0
                        self.baths_hit=0
                        return
                    if event.key == pygame.K_ESCAPE:
                        pygame.quit()
                        sys.exit()

            self.window.blit(source=self.surf, dest=self.rect)

            # Desenha as mensagens na tela limpa
            self.draw_text(50, title, text_color, (WIN_WIDTH // 2 - 140, 100))
            self.draw_text(22, "Pressione ENTER para jogar de novo", (255, 255, 255), (WIN_WIDTH // 2 - 200, 180))
            self.draw_text(18, "Pressione ESC para sair", (255, 255, 255), (WIN_WIDTH // 2 - 110, 220))
            pygame.display.flip()
            clock.tick(60)

