import random
import math
import pygame

class Particle:
    def __init__(self, x, y):
        angle = random.uniform(0, math.tau)
        speed = random.uniform(2, 6)

        self.x = x
        self.y = y
        self.vx = math.cos(angle) * speed
        self.vy = math.sin(angle) * speed

        self.life = random.randint(20, 40)
        self.radius = random.randint(2, 4)

        self.color = random.choice([
            (255, 200, 80),
            (255, 120, 80),
            (255, 255, 255)
        ])

    def update(self):
        self.x += self.vx
        self.y += self.vy
        self.vy += 0.15
        self.life -= 1

    def draw(self, screen):
        if self.life > 0:
            pygame.draw.circle(
                screen,
                self.color,
                (int(self.x), int(self.y)),
                self.radius
            )


def explode(particles, x, y, amount=35):
    for _ in range(amount):
        particles.append(Particle(x, y))
