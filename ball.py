import random
import math
import pygame

WIDTH, HEIGHT = 900, 520

class Ball:
    def __init__(self, speed_scale=1.0):
        self.radius = 24
        self.x = random.randint(self.radius, WIDTH - self.radius)
        self.y = random.randint(self.radius, HEIGHT - self.radius)

        angle = random.uniform(0, math.tau)
        speed = random.uniform(2.2, 3.8) * speed_scale
        self.vx = math.cos(angle) * speed
        self.vy = math.sin(angle) * speed

        self.color = (120, 140, 255)

    def update(self):
        self.x += self.vx
        self.y += self.vy

        if self.x <= self.radius or self.x >= WIDTH - self.radius:
            self.vx *= -1
        if self.y <= self.radius or self.y >= HEIGHT - self.radius:
            self.vy *= -1

    def draw(self, screen):
        pygame.draw.circle(
            screen,
            self.color,
            (int(self.x), int(self.y)),
            self.radius
        )

    def is_hit(self, mx, my):
        return (mx - self.x) ** 2 + (my - self.y) ** 2 <= self.radius ** 2
