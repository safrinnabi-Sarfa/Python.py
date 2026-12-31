import pygame
import random
import os

# Game settings
SCREEN_WIDTH = 500
SCREEN_HEIGHT = 400
MOVEMENT_SPEED = 5
FONT_SIZE = 45
TOTAL_FOOD = 5

pygame.init()

# Create screen
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Pet Food Collection Game")

clock = pygame.time.Clock()

# Fonts
font = pygame.font.SysFont("Arial", FONT_SIZE)
small_font = pygame.font.SysFont("Arial", 25)

# Load background
try:
    background_image = pygame.image.load("pet_bg.jpg").convert()
    background_image = pygame.transform.scale(
        background_image, (SCREEN_WIDTH, SCREEN_HEIGHT)
    )
except pygame.error:
    background_image = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
    background_image.fill((200, 230, 200))

# Load pet image
try:
    pet_image = pygame.image.load("dog.png").convert_alpha()
    pet_image = pygame.transform.scale(pet_image, (55, 55))
except pygame.error:
    pet_image = pygame.Surface((55, 55), pygame.SRCALPHA)
    pygame.draw.circle(pet_image, (150, 90, 50), (27, 27), 25)


class Pet(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pet_image
        self.rect = self.image.get_rect()
        self.rect.x = 30
        self.rect.y = 180

    def move(self, x_change, y_change):
        self.rect.x += x_change
        self.rect.y += y_change

        # Keep pet inside screen
        self.rect.clamp_ip(screen.get_rect())


class Food(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()

        self.image = pygame.Surface((30, 30), pygame.SRCALPHA)

        pygame.draw.circle(self.image, (255, 165, 0), (15, 15), 13)

        pygame.draw.circle(self.image, (200, 100, 0), (15, 15), 13, 2)

        self.rect = self.image.get_rect()
        self.random_position()

    def random_position(self):
        self.rect.x = random.randint(70, SCREEN_WIDTH - self.rect.width)

        self.rect.y = random.randint(0, SCREEN_HEIGHT - self.rect.height)


# Create sprites
all_sprites = pygame.sprite.Group()

pet = Pet()
pet_food = Food()

all_sprites.add(pet)
all_sprites.add(pet_food)

# Game variables
running = True
food_collected = 0

# Main game loop
while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    if food_collected < TOTAL_FOOD:

        keys = pygame.key.get_pressed()

        x_change = (keys[pygame.K_RIGHT] - keys[pygame.K_LEFT]) * MOVEMENT_SPEED

        y_change = (keys[pygame.K_DOWN] - keys[pygame.K_UP]) * MOVEMENT_SPEED

        pet.move(x_change, y_change)

        # Check collision
        if pet.rect.colliderect(pet_food.rect):

            food_collected += 1

            if food_collected < TOTAL_FOOD:
                pet_food.random_position()
            else:
                pet_food.kill()

    # Draw background
    screen.blit(background_image, (0, 0))

    # Draw sprites
    all_sprites.draw(screen)

    # Display score
    score_text = small_font.render(
        f"Food: {food_collected}/{TOTAL_FOOD}", True, (0, 0, 0)
    )

    screen.blit(score_text, (10, 10))

    # Winning message
    if food_collected == TOTAL_FOOD:

        message = font.render("You Win!", True, (0, 150, 0))

        text_x = (SCREEN_WIDTH - message.get_width()) // 2

        text_y = (SCREEN_HEIGHT - message.get_height()) // 2

        screen.blit(message, (text_x, text_y))

    pygame.display.flip()

    clock.tick(60)

pygame.quit()
