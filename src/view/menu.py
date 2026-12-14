import math
import random

import pygame

from src.config.assets import SPRITES
from src.config.settings import SCREEN_WIDTH, SCREEN_HEIGHT
from src.view.hud import IVORY, INK, MINT, PINK


class Menu:
    def __init__(self):
        self.background = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        bg = self.background
        bg.fill(INK)
        rng = random.Random(42)
        for _ in range(360):
            x, y = rng.randrange(SCREEN_WIDTH), rng.randrange(SCREEN_HEIGHT)
            pygame.draw.circle(bg, (83, 61, 93), (x, y), rng.choice([1, 1, 2]))
        center = (920, 376)
        for radius in (222, 231, 278):
            pygame.draw.circle(bg, (110, 53, 86), center, radius, 2)
        for angle in range(0, 360, 10):
            v = pygame.Vector2(1, 0).rotate(angle)
            pygame.draw.line(bg, PINK, v*240+center, v*(270 if angle % 30 == 0 else 248)+center, 2)
        pygame.draw.circle(bg, PINK, center, 202)
        for y in range(380, 580, 14):
            pygame.draw.line(bg, INK, (710, y), (1130, y), 1+(y-380)//22)
        self.hero = pygame.transform.scale(SPRITES["reaper_with_grimoire(prob)"], (384, 384))
        title = pygame.font.Font(None, 116)
        self.font = pygame.font.Font(None, 36)
        bg.blit(self.font.render("ЧИСТИЛИЩЕ   /   НОЧНАЯ СМЕНА", True, MINT), (110, 126))
        bg.blit(title.render("REAPER", True, IVORY), (106, 184))
        bg.blit(title.render("CLEANER", True, PINK), (106, 267))
        self.buttons = [
            ("play", "Играть", pygame.Rect(110, 414, 368, 60)),
            ("controls", "Управление", pygame.Rect(110, 490, 368, 60)),
            ("quit", "Выход", pygame.Rect(110, 566, 368, 60)),
        ]

    def draw(self, screen):
        screen.blit(self.background, (0, 0))
        bob = int(9 * math.sin(pygame.time.get_ticks() / 460))
        screen.blit(self.hero, self.hero.get_rect(center=(920, 385+bob)))
        hovered = self.handle_click(pygame.mouse.get_pos()) or "play"
        for action, text, rect in self.buttons:
            active = hovered == action
            pygame.draw.rect(screen, MINT if active else (48, 39, 63), rect, border_radius=6)
            label = self.font.render(text, True, INK if active else IVORY)
            screen.blit(label, label.get_rect(midleft=(rect.left+22, rect.centery)))
            if active:
                screen.blit(self.font.render(">", True, INK), (rect.right-42, rect.y+17))

    def handle_click(self, pos):
        for action, _, rect in self.buttons:
            if rect.collidepoint(pos):
                return action
