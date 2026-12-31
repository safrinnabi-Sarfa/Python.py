import pygame
import random

# Initialize Pygame
pygame.init()

# Custom event IDs
CAR_COLOR_CHANGE_EVENT = pygame.USEREVENT + 1
SIGNAL_CHANGE_EVENT = pygame.USEREVENT + 2

# Colours
ROAD = pygame.Color("darkgray")
WHITE = pygame.Color("white")
YELLOW = pygame.Color("yellow")
BLUE = pygame.Color("blue")
ORANGE = pygame.Color("orange")
RED = pygame.Color("red")
GREEN = pygame.Color("green")
BLACK = pygame.Color("black")
DARK_RED = pygame.Color("darkred")
DARK_GREEN = pygame.Color("darkgreen")

# Screen dimensions
SCREEN_WIDTH = 600
SCREEN_HEIGHT = 400

# Create the game window
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Smart Traffic Signal Simulator")

# Create a clock
clock = pygame.time.Clock()


# Car sprite class
class Car(pygame.sprite.Sprite):

    def __init__(self, color, width, height):
        super().__init__()

        self.image = pygame.Surface((width, height))
        self.image.fill(color)

        self.rect = self.image.get_rect()
        self.rect.x = 50
        self.rect.y = 300

        self.velocity = 3

    def update(self):
        global signal_color

        # Move only when the signal is green
        if signal_color == GREEN:
            self.rect.x += self.velocity

            # Check road boundaries
            if self.rect.right >= SCREEN_WIDTH:
                self.rect.right = SCREEN_WIDTH
                self.velocity = -abs(self.velocity)

                pygame.event.post(pygame.event.Event(CAR_COLOR_CHANGE_EVENT))

            elif self.rect.left <= 0:
                self.rect.left = 0
                self.velocity = abs(self.velocity)

                pygame.event.post(pygame.event.Event(CAR_COLOR_CHANGE_EVENT))

    # Change car colour
    def change_color(self):
        self.image.fill(random.choice([WHITE, YELLOW, BLUE, ORANGE]))


# Function to change traffic signal
def change_signal():
    global signal_color

    if signal_color == RED:
        signal_color = GREEN
    else:
        signal_color = RED


# Create sprite group
all_sprites = pygame.sprite.Group()

# Create car
car = Car(WHITE, 70, 35)
all_sprites.add(car)

# Starting signal colour
signal_color = RED

# Signal timer: change every 3 seconds
pygame.time.set_timer(SIGNAL_CHANGE_EVENT, 3000)

# Main game loop
running = True

while running:

    # Handle events
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        elif event.type == CAR_COLOR_CHANGE_EVENT:
            car.change_color()

        elif event.type == SIGNAL_CHANGE_EVENT:
            change_signal()

    # Update sprites
    all_sprites.update()

    # Draw road
    screen.fill(ROAD)

    # Draw road divider lines
    for x in range(0, SCREEN_WIDTH, 80):
        pygame.draw.rect(screen, WHITE, (x, 345, 45, 5))

    # Draw traffic signal box
    pygame.draw.rect(screen, BLACK, (275, 40, 50, 110))

    # Draw red light
    pygame.draw.circle(screen, RED if signal_color == RED else DARK_RED, (300, 70), 18)

    # Draw green light
    pygame.draw.circle(
        screen, GREEN if signal_color == GREEN else DARK_GREEN, (300, 120), 18
    )

    # Draw car
    all_sprites.draw(screen)

    # Refresh display
    pygame.display.flip()

    # Limit frame rate
    clock.tick(60)

# Quit Pygame
pygame.quit()
