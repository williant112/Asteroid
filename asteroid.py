import pygame
import random
from constants import *
from circleshape import *
from logger import log_event

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
    
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        
        # If small asteroid then we're done
        if self.radius <= ASTEROID_MIN_RADIUS:
            return

        log_event("asteroid_split")
       
        # Set the angle for new asteroids
        angle = random.uniform(20, 50)
        vector1 = self.velocity.rotate(angle)
        vector2 = self.velocity.rotate(-angle)
        
        # Set the radius for new asteroids
        new_radius = self.radius - ASTEROID_MIN_RADIUS

        # Spawn 2 asteroids
        asteroid_1 = Asteroid(self.position.x, self.position.y, new_radius)
        asteroid_2 = Asteroid(self.position.x, self.position.y, new_radius)
        asteroid_1.velocity = vector1 * 1.2
        asteroid_2.velocity = vector2 * 1.2
