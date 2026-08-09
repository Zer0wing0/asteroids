import pygame
import random
from  circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event

class Asteroid(CircleShape):

    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.circle(screen, "red", self.position, self.radius, LINE_WIDTH)

    def update(self, dt: float) -> None:
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            rnd = random.uniform(20, 50)
            vector_a = self.velocity.rotate(rnd)
            vector_b = self.velocity.rotate(-rnd)
            new_radius = self.radius - ASTEROID_MIN_RADIUS
            child_a = Asteroid(self.position[0], self.position[1], new_radius)
            child_b = Asteroid(self.position[0], self.position[1], new_radius)
            child_a.velocity = vector_a * 1.2
            child_b.velocity = vector_b * 1.2