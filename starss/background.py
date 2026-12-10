# background.py
import pygame
import math
import random


def make_gradient(width, height, top, bottom):
    surf = pygame.Surface((width, height))
    for y in range(height):
        t = y / height                      
        color = tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3))
        pygame.draw.line(surf, color, (0, y), (width, y))
    return surf


colors = [(255,187,92), (227,200,0), (255,223,161)]


class Star:
    def __init__(self, width, height):
        self.x = random.randint(0, width)
        self.y = random.randint(0, height)
        self.size = random.choice([1, 1, 1, 2, 2, 3])   
        self.phase = random.uniform(0, 2 * math.pi)     
        self.speed = random.uniform(0.5, 2.5)
        self.color = random.choice(colors)        


    def draw(self, screen, t):
        brightness = 0.2 + 0.3 * math.sin(t * self.speed + self.phase)
        c = int(200 * brightness)
        pygame.draw.circle(screen, self.color, (self.x, self.y), self.size)


class ShootingStar:

    def __init__(self, width, height):
        self.x = random.randint(0, width)
        self.y = random.randint(0, height // 2)
        angle = random.uniform(math.radians(20), math.radians(50))
        speed = random.uniform(10, 16)
        self.vx = math.cos(angle) * speed
        self.vy = math.sin(angle) * speed
        self.max_life = 45
        self.life = self.max_life

    def update(self):
        self.x += self.vx
        self.y += self.vy
        self.life -= 1

    def draw(self, screen):
        fade = self.life / self.max_life            
        c = int(255 * fade)
        end = (self.x - self.vx * 5, self.y - self.vy * 5)   
        pygame.draw.line(screen, (c, c, c), (self.x, self.y), end, 2)


class Sky:

    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.gradient = make_gradient(width, height, (20,0,41), (0,0,91))
        self.stars = [Star(width, height) for _ in range(250)]
        self.shooting = []

    def draw(self, screen, t):
        screen.blit(self.gradient, (0, 0))

        for star in self.stars:
            star.draw(screen, t)

        if random.random() < 0.005:
            self.shooting.append(ShootingStar(self.width, self.height))

        for s in self.shooting:
            s.update()
            s.draw(screen)
        self.shooting = [s for s in self.shooting if s.life > 0]