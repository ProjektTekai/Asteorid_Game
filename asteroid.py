from pygame.surface import Surface
import pygame
from constants import ASTEROID_MAX_RADIUS, ASTEROID_MIN_RADIUS, LINE_WIDTH
from circleshape import CircleShape
from logger import log_event
import random

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen: pygame.Surface):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += (self.velocity * dt)

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            rendom_vector = random.uniform(20, 50)
            new_vector_1 = self.velocity.rotate(rendom_vector)
            new_vector_2 = self.velocity.rotate(-rendom_vector)
            new_radius = self.radius - ASTEROID_MIN_RADIUS
            asteroid_new_1 = Asteroid(self.position.x, self.position.y, new_radius)
            asteroid_new_2 = Asteroid(self.position.x, self.position.y, new_radius)
            asteroid_new_1.velocity = new_vector_1 * 1.2
            asteroid_new_2.velocity = new_vector_2 * 1.2
