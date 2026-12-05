import pygame
import constants
from circleshape import CircleShape
import random

from logger import log_event

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, constants.LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= constants.ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            rand = random.uniform(20,50)
            f1_new = self.velocity.rotate(rand)
            f2_new = self.velocity.rotate(-rand)
            n_rad = self.radius - constants.ASTEROID_MIN_RADIUS
            poof_1 = Asteroid(self.position[0], self.position[1], n_rad)
            poof_2 = Asteroid(self.position[0], self.position[1], n_rad)
            poof_1.velocity = f1_new * 1.2
            poof_2.velocity = f2_new
