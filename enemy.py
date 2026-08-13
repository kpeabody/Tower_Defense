import pygame
from pygame.math import Vector2

class Enemy(pygame.sprite.Sprite):
    def __init__(self, waypoints, image):
        super().__init__()
        self.waypoints = waypoints
        # Converts the first waypoint into a Vector2 and stores it as the enemy's current position.  In this case first pos is (1050, 110)
        self.pos = Vector2(self.waypoints[0])
        #Sets the target waypoint index to 1, which means the enemy will move towards the second waypoint in the list. At least initially...
        self.target_waypoint = 1
        self.image = image
        self.rect = self.image.get_rect()
        # Sets the center of the enemy's rect to its initial position.
        self.rect.center = self.pos


    """
    #as the game progresses it wont be practical to move each enemy individually
    if I didn't have this line then this:
    
    for enemy in enemy_group:
        enemy.move()

    would have to be added before the draw method in the main game loop
    """
    def update(self):
        self.move()

    def move(self):
        #define a target waypoint
        if self.target_waypoint < len(self.waypoints):
            #Gets the next waypoint from the waypoints list and converts it into a Vector2.
            self.target = Vector2(self.waypoints[self.target_waypoint])
            #This calculates the direction and distance from the enemy to the target.
            self.movement = self.target - self.pos
        else:
            self.kill()

        #calculates the Euclidean length of the vector which follows from the Pythagorean theorem: vec.length() == math.sqrt(vec.x**2 + vec.y**2)
        #calculate distance to target/the next turn
        dist = self.movement.length()

        #Check if remaining distance to target is greater than enemy movement speed of 1 pixel per update.
        if dist >= 1:
            #normalize() takes the vector and changes its length to 1, while keeping the same direction.  This makes the enemy move 1 pixel per update toward the target.
            self.pos += self.movement.normalize()
        else:
            #makes sure the enemy doesn't normalize if the distance is 0
            if dist != 0:
                self.pos += self.movement.normalize() * dist
            self.target_waypoint += 1

        #Updates the center of the enemy's rect to its new position.
        self.rect.center = self.pos