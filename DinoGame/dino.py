import pygame
import random
from pygame.locals import *
import time

pygame.init()


def game():
    screen = pygame.display.set_mode((700, 250))
    clock = pygame.time.Clock()
    font = pygame.font.Font("freesanbold.ttf", 20)

    check_point = pygame.mixer.Sound("checkPoint.wav")
    check_point = pygame.mixer.Sound("die.wav")
    dino_icon = pygame.image.load("lemun.jpeg")
    pygame.display.set_icon(dino_icon)
    pygame.display.set_caption("Dino Run")
    

game()
