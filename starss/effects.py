# effects.py
import pygame
import math
import random


class Particle:
    """Одна искра салюта."""

    def __init__(self, x, y):
        angle = random.uniform(0, 2 * math.pi)       # случайное направление
        speed = random.uniform(1, 6)                 # случайная скорость
        self.x = x
        self.y = y
        self.vx = math.cos(angle) * speed            # скорость по x
        self.vy = math.sin(angle) * speed            # скорость по y
        self.life = random.randint(40, 80)           # сколько кадров живёт
        self.max_life = self.life
        self.color = random.choice([
            (255, 220, 120), (255, 140, 200), (140, 200, 255), (255, 255, 255)
        ])

    def update(self):
        self.x += self.vx
        self.y += self.vy
        self.vy += 0.08                              # «гравитация»: искры постепенно падают
        self.vx *= 0.99                              # лёгкое сопротивление воздуха
        self.life -= 1

    def draw(self, screen):
        fade = self.life / self.max_life             # от 1 до 0
        color = tuple(int(c * fade) for c in self.color)   # чем старше искра, тем темнее
        radius = max(1, int(3 * fade))               # и тем меньше
        pygame.draw.circle(screen, color, (int(self.x), int(self.y)), radius)


def burst(particles, x, y, count=60):
    """Добавляет в список particles целый взрыв из count искр в точке (x, y)."""
    particles.extend(Particle(x, y) for _ in range(count))
