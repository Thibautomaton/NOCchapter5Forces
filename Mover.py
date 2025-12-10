import pygame.display
from Box2D.b2 import circleShape
from settings import pixelsToWorld, scalarPixelsToWorld, worldToPixels


class Mover():
    def __init__(self, x, y, mass, world):
        self.x = x
        self.y = y
        self.radius = mass
        self.mass = mass

        self.display_surface = pygame.display.get_surface()

        self.body = world.CreateDynamicBody(
            position = pixelsToWorld((self.x, self.y))
        )

        cs = circleShape(
            radius = scalarPixelsToWorld(self.radius)
        )

        self.body.CreateFixture(
            shape = cs,
            friction = 0.3,
            density = 0.5,
            restitution=0.5
        )

    def applyForce(self, force):
        pos = self.body.worldCenter
        self.body.ApplyForce(force, pos, wake=True)


    def display(self):
        color = (175, 175, 175)
        border = (255, 255, 255)

        pygame.draw.circle(self.display_surface, color, worldToPixels(self.body.transform.position), self.radius)
        pygame.draw.circle(self.display_surface, border, worldToPixels(self.body.transform.position), self.radius, 2)


