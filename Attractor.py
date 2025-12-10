import pygame.display

from settings import *
from Box2D.b2 import circleShape

class Attractor():
    def __init__(self, world):
        self.x = WIDTH/2
        self.y = HEIGHT/2

        self.r = 50

        self.mass = 50
        self.G = 0.5

        self.display_surface = pygame.display.get_surface()

        self.body = world.CreateStaticBody(
            position = pixelsToWorld((self.x, self.y))
        )

        cs = circleShape(
            radius = scalarPixelsToWorld(self.r)
        )

        self.body.CreateFixture(
            shape = cs,
            friction = 0.3,
            restitution = 1,
            density=0.5
        )


    def attract(self, mover):
        force = self.body.worldCenter - mover.body.worldCenter

        distance = force.length

        distance = min(25, max(5, distance))

        force.Normalize()
        strength = (self.G*self.mass * mover.mass)/(distance**2)

        force = force* strength
        return force

    def display(self):
        color = (0, 255, 0)
        border = (255, 255, 255)

        pygame.draw.circle(self.display_surface, color, (self.x, self.y), self.r)
        pygame.draw.circle(self.display_surface, border, (self.x, self.y), self.r, 2)

