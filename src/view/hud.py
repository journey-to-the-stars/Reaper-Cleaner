import pygame
from src.config.settings import GRIMOIR_COOLDOWN, NUM_FLOORS
from src.model.player import DASH_COOLDOWN

MINT = (103, 241, 209)
PINK = (255, 91, 123)
IVORY = (255, 240, 212)
INK = (17, 15, 32)


class HUD:
    def __init__(self, player):
        self.player = player
        self.font = pygame.font.Font(None, 22)
        self.hits = []
        self.trail = []

    def hit(self, enemy, damage):
        self.hits.append((enemy.rect.midtop, round(damage), 0.48))

    def update(self, dt):
        self.hits = [(pos, n, t-dt) for pos, n, t in self.hits if t > dt]
        self.trail = [(pos, t-dt) for pos, t in self.trail if t > dt]
        if self.player.dash_time:
            self.trail.append((self.player.rect.center, 0.18))

    def draw_effects(self, screen, camera, enemies):
        for enemy in enemies:
            if 0 < enemy.hp < enemy.max_hp:
                x, y = camera.apply(enemy).midtop
                pygame.draw.rect(screen, INK, (x-21, y-8, 42, 6))
                pygame.draw.rect(screen, PINK, (x-20, y-7, int(40*enemy.hp/enemy.max_hp), 4))
        for (x, y), t in self.trail:
            pygame.draw.circle(screen, MINT, (x+camera.offset_x, y+camera.offset_y), int(115*t), 2)
        for (x, y), n, t in self.hits:
            label = self.font.render(str(n), True, IVORY, INK)
            screen.blit(label, (x+camera.offset_x-8, y+camera.offset_y-60+int(70*t)))
        p = self.player
        center = camera.apply(p).center
        if p.i_frames > 0:
            pygame.draw.circle(screen, MINT if p.dash_time else PINK, center, 35, 2)
        if p.grimoir_charging:
            charge = min(1, p.grimoir_charge / p.grimoir_charge_time)
            ring = pygame.Rect(0, 0, 78, 78)
            ring.center = center
            pygame.draw.arc(screen, IVORY if charge == 1 else MINT, ring, 0, 6.284*charge, 4)

    def draw(self, screen, floor=1, count=0):
        p = self.player
        pygame.draw.rect(screen, INK, (12, 8, 722, 48), border_radius=8)
        charge = min(1, p.grimoir_charge / p.grimoir_charge_time)
        magic = charge if p.grimoir_charging else 1 - p.grimoir_cooldown / GRIMOIR_COOLDOWN
        bars = [
            (f"Жизнь   {int(p.hp)} / {int(p.max_hp)}", p.hp/p.max_hp, PINK),
            ("Shift    Рывок", 1-p.dash_cooldown/DASH_COOLDOWN, MINT),
            ("Отпусти ПКМ" if charge == 1 else "ПКМ    Гримуар", magic, (204, 154, 255)),
        ]
        for i, (name, value, color) in enumerate(bars):
            x = 26 + 162*i
            screen.blit(self.font.render(name, True, IVORY), (x, 16))
            pygame.draw.rect(screen, (61, 52, 77), (x, 38, 146, 6))
            pygame.draw.rect(screen, color, (x, 38, int(146*max(0, min(1, value))), 6))
        status = f"Этаж {floor}/{NUM_FLOORS}     " + (f"Врагов {count}" if count else "Чисто")
        screen.blit(self.font.render(status, True, MINT), (524, 24))
