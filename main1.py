import pygame
#allows us to use the operating system dependent functionality
import os
import enemy
from pathlib import Path
import world

#initialise pygame
pygame.init()

#create clock
clock = pygame.time.Clock()

#variables
SCREEN_WIDTH = 1000
SCREEN_HEIGHT = 600
FPS = 60

#Identify the base directory of the project
BASE_DIR = os.path.dirname(__file__)
#Holds the filesystem path
enemy_path = os.path.join(BASE_DIR, 'enemy_1.png')
map_path = os.path.join(BASE_DIR, 'pumpkin_patch.png')

#create game window
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Tower Defence Game")

#load images
map_image = pygame.image.load(map_path).convert_alpha()
enemy_image = pygame.image.load(enemy_path).convert_alpha()

# Scale map image to fit the screen
map_image = pygame.transform.smoothscale(map_image, (SCREEN_WIDTH, SCREEN_HEIGHT))

#create world
world = world.World(map_image)

#create groups
enemy_group = pygame.sprite.Group()

#waypoints
waypoints = [
    (1050, 110),  
    (50, 115),    
    (50, 215),    
    (950, 265),   
    (950, 375),   
    (50, 400),   
    (75, 485),
    (1050, 495)
    ]

#enemy instance
enemy = enemy.Enemy(waypoints, enemy_image)
enemy_group.add(enemy)

#allows the window to continue running instead of closing immediately
#game loop
run = True
while run:

    clock.tick(FPS)

    
    #update groups & moves them
    enemy_group.update()

    #draw world (background)
    world.draw(screen)

    #draw groups (on top of the world)
    enemy_group.draw(screen)

    #draw enemy path
    pygame.draw.lines(screen, "red", False, waypoints)

    #event handler
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

    #update display & flip prevents flickering instead of doing update()
    pygame.display.flip()

pygame.quit()

class monkey:
    def __init__(self):
        self.name = "Monkey"
        self.damage = 5