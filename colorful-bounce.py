import pygame
import random

# initialize Pygame
pygame.init()

# custom event IDs for color change events
SPRITE_COLOR_CHANGE_EVENT = pygame.USEREVENT + 1
BACKGROUND_COLOR_CHANGE_EVENT = pygame.USEREVENT + 2

# define background colors
BLUE = pygame.Color("blue")
LIGHTBLUE = pygame.Color("lightblue")
DARKBLUE = pygame.Color("darkblue")

# define sprite colors
YELLOW = pygame.Color("yellow")
MAGNETA = pygame.Color("magenta")
ORANGE = pygame.Color("orange")
WHITE = pygame.Color("white")


# sprite class representing moving object
class Sprite(pygame.sprite.Sprite):
    # call to parent class (sprite) constructor
    def __init__(self, color, width, height):
        # create sprites surface with dimensions and fill with color
        super().__init__()
        # get sprites rect defining its position and size
        self.image = pygame.Surface([width, height])
        self.image.fill(color)
        # set initial velocity to random direction
        self.rect = self.image.get_rect()
        self.velocity = [random.choice([-1, 1]), random.choice([-1, 1])]

        # method to update sprite position
        def update(self):
            # move sprite by its velocity
            self.rect.move_ip(self.velocity)
            # flag to track if sprite has hit boundary
            boundary_hit = False
            # check for collision with screen boundaries and reverse velocity
            if self.rect.left <= 0 or self.rect.right >= 500:
                self.velocity[0] = -self.velocity[0]
                boundary_hit = True
            # check for collision with top and bottom boundaries
            if self.rect.top <= 0 or self.rect.bottom >= 400:
                self.velocity[1] = -self.velocity[1]
                boundary_hit = True

                # if a boundary was hit, post to change colors
                if boundary_hit:
                    pygame.event.post(pygame.event.Event(SPRITE_COLOR_CHANGE_EVENT))
                    pygame.event.post(pygame.event.Event(BACKGROUND_COLOR_CHANGE_EVENT))

        # Function to change background color
        def change_background_color():
            global bg_color
            bg_color = random.choice([BLUE, LIGHTBLUE, DARKBLUE])

        # create a group to hold the sprite
        all_sprites_list = pygame.sprite.Group()
        # instantiate the sprite
        spl = Sprite(WHITE, 20, 30)
        # randomly position the sprite
        spl.rect.x = random.randint(0, 480)
        spl.rect.y = random.randint(0, 370)
        # add the sprite to the group
        all_sprites_list.add(spl)

        # Create game window
        screen = pygame.display.set_mode((500, 400))
        # set window title
        pygame.display.set_caption("Boundary Sprite")
        # set the initial background color
        bg_color = BLUE
        # apply background color
        screen.fill(bg_color)

        # game loop control flag
        exit = False
        # create a clock object to manage frame rate
        clock = pygame.time.Clock()

        # main game loop
        while not exit:
            # Event handling loop
            for event in pygame, event.get():
                # if window close button is clicked, exit the game
                if event.type == pygame.QUIT:
                    exit = True
                    # if sprite color change event is triggered, change sprite color
                elif event.type == SPRITE_COLOR_CHANGE_EVENT:
                    spl.change_color()
                    # if background color change event is triggered, change background color
                elif event.type == BACKGROUND_COLOR_CHANGE_EVENT:
                    change_background_color()

                    # update all sprites
                    all.sprites_list.update()
                    # fill screen with current background color
                    screen.fill(bg_color)
                    # draw all sprites on the screen
                    all_sprites_list.draw(screen)

                    # refresh the display


pygame.display.flip()
# limit frame rate to 240 fps
clock.tick(240)

# uninitialize all of pygames modules
pygame.quit()
