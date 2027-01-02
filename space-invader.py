import math
import random
import pygame
#constants
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 500
PLAYER_START_X = 370
PLAYER_START_Y = 380
ENEMIES_START_Y_MIN = 50
ENEMIES_START_Y_MAX = 150
ENEMIES_SPEED_X = 4
ENEMIES_SPEED_Y = 40
BULLET_SPEED_Y = 10
COLLISION_DISTANCE = 27

#initialize pygame
pygame.init()

#set the screen
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
#caption and icon
pygame.display.set_caption("Space Invader")
icon = pygame.display.set_icon("ufo.png")
pygame.display.set_icon(icon)

#player
playerimg = pygame.image.load("player.png")
playerx =PLAYER_START_X
playery = PLAYER_START_Y
playerx_change = 0

#enemy
enemyImg = []
enemyx = []
enemyy = []
enemyx_change = []
enemyy_change = []
num_of_enemies = 6

