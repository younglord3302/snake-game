import pygame
import random

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)

# Block size
BLOCK_SIZE = 20

# Speed
SNAKE_SPEED = 15

# Window size
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600

# Init pygame
pygame.init()
clock = pygame.time.Clock()
screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("Snake Game")
font = pygame.font.SysFont(None, 50)

def draw_snake(snake_body):
    for block in snake_body:
        pygame.draw.rect(screen, GREEN, [block[0], block[1], BLOCK_SIZE, BLOCK_SIZE])

def draw_food(food_pos):
    pygame.draw.rect(screen, RED, [food_pos[0], food_pos[1], BLOCK_SIZE, BLOCK_SIZE])

def generate_food(snake_body):
    while True:
        x = random.randint(0, WINDOW_WIDTH - BLOCK_SIZE) // BLOCK_SIZE * BLOCK_SIZE
        y = random.randint(0, WINDOW_HEIGHT - BLOCK_SIZE) // BLOCK_SIZE * BLOCK_SIZE
        if (x, y) not in snake_body:
            return (x, y)

def message(msg, color):
    mesg = font.render(msg, True, color)
    screen.blit(mesg, [WINDOW_WIDTH / 6, WINDOW_HEIGHT / 3])

def game_loop():
    game_over = False
    game_close = False
    x1 = WINDOW_WIDTH / 2
    y1 = WINDOW_HEIGHT / 2
    x1_change = 0
    y1_change = 0
    snake_body = []
    length_of_snake = 1
    food_pos = generate_food(snake_body)

    while not game_over:
        while game_close:
            screen.fill(BLACK)
            message("Game Over! Press Q-Quit or C-Play Again", RED)
            pygame.display.update()
            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        game_over = True
                        game_close = False
                    if event.key == pygame.K_c:
                        game_loop()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game_over = True
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    x1_change = -BLOCK_SIZE
                    y1_change = 0
                elif event.key == pygame.K_RIGHT:
                    x1_change = BLOCK_SIZE
                    y1_change = 0
                elif event.key == pygame.K_UP:
                    y1_change = -BLOCK_SIZE
                    x1_change = 0
                elif event.key == pygame.K_DOWN:
                    y1_change = BLOCK_SIZE
                    x1_change = 0

        if x1 >= WINDOW_WIDTH or x1 < 0 or y1 >= WINDOW_HEIGHT or y1 < 0:
            game_close = True

        x1 += x1_change
        y1 += y1_change

        screen.fill(BLACK)
        score = length_of_snake - 1
        value = font.render("Score: " + str(score), True, WHITE)
        screen.blit(value, [0, 0])
        draw_food(food_pos)
        snake_head = [x1, y1]
        snake_body.append(snake_head)
        if len(snake_body) > length_of_snake:
            del snake_body[0]

        for x in snake_body[:-1]:
            if x == snake_head:
                game_close = True

        draw_snake(snake_body)
        pygame.display.update()

        if x1 == food_pos[0] and y1 == food_pos[1]:
            food_pos = generate_food(snake_body)
            length_of_snake += 1

        clock.tick(SNAKE_SPEED)

    pygame.quit()
    quit()

game_loop()
