# This is a sample Python script.
import random
import sys

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.

import pygame
import Box2D
from Attractor import Attractor
from Mover import Mover
from settings import *

pygame.init()

display_surface = pygame.display.set_mode((WIDTH, HEIGHT))

pygame.display.set_caption("Forces")


world = Box2D.b2World(gravity=(0, 0), doSleep=False)
clock = pygame.time.Clock()

attractor = Attractor(world)

movers = []

while True:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type==pygame.MOUSEBUTTONDOWN:
            x, y = pygame.mouse.get_pos()
            movers.append(Mover(x, y, random.uniform(20, 50), world))

    display_surface.fill((0,0,0))
    world.Step(STEP, 6, 2)

    for mover in movers:
        force = attractor.attract(mover)
        mover.applyForce(force)
        mover.display()
    attractor.display()


    clock.tick(TARGET_FPS)
    pygame.display.update()


# See PyCharm help at https://www.jetbrains.com/help/pycharm/
