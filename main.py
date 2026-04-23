import pygame
import sys
from constants import *
from logger import log_state, log_event
from player import *
from asteroidfield import *
from shot import *


def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0

    # Create groups
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    # Adds a tuple of groups to the class as containers so it gets registered to
    Player.containers = (updatable, drawable)
    Asteroid.containers = (updatable, drawable, asteroids)
    AsteroidField.containers = (updatable)
    Shot.containers = (updatable, drawable, shots)

    # Initiate class objects
    qbey = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    field = AsteroidField()

    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")




    while True:
        log_state()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        screen.fill("black")

        # Update group
        updatable.update(dt)

        # Check collision with asteroids
        for asteroid_instance in asteroids:
            if asteroid_instance.collides_with(qbey):
                log_event("player_hit")
                print("Game over!")
                sys.exit()

            for bullet in shots:
                if asteroid_instance.collides_with(bullet):
                    log_event("asteroid_shot")
                    bullet.kill()
                    asteroid_instance.split()

        # Draw group, need to be looped because pygame's draw method is different from the class' draw method
        for class_instance in drawable:
            class_instance.draw(screen)

        pygame.display.flip()

        dt = clock.tick(60) / 1000

        

    


    

if __name__ == "__main__":
    main()
