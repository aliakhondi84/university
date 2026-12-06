import pygame
import random
pygame.init()
WIDTH = 500
HEIGHT = 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Car Racing Game")
clock = pygame.time.Clock()
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (65, 65, 65)
GREEN = (30, 150, 60)
RED = (220, 30, 30)
BLUE = (30, 100, 230)
YELLOW = (240, 220, 20)
font = pygame.font.SysFont(None, 40)
car_width = 50
car_height = 90
car_x = WIDTH // 2 - car_width // 2
car_y = HEIGHT - 130
car_speed = 7
enemies = []
enemy_speed = 5
score = 0
game_over = False
line_y = 0
SPAWN_ENEMY = pygame.USEREVENT + 1
pygame.time.set_timer(SPAWN_ENEMY, 900)
def draw_car(x, y, color):
    pygame.draw.rect(screen, color, (x, y, 50, 90), border_radius=10)
    pygame.draw.rect(screen, (150, 220, 240),(x + 8, y + 15, 34, 20), border_radius=5)
    pygame.draw.rect(screen, (150, 220, 240),(x + 8, y + 55, 34, 18), border_radius=5)
    pygame.draw.rect(screen, BLACK, (x - 5, y + 15, 7, 22))
    pygame.draw.rect(screen, BLACK, (x + 48, y + 15, 7, 22))
    pygame.draw.rect(screen, BLACK, (x - 5, y + 58, 7, 22))
    pygame.draw.rect(screen, BLACK, (x + 48, y + 58, 7, 22))
running = True
while running:
    clock.tick(60)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == SPAWN_ENEMY and not game_over:
            enemy_x = random.randint(100, 350)
            enemy_color = random.choice([RED, BLUE, YELLOW])
            enemies.append([enemy_x, -100, enemy_color])
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.KSCAN_KP_ENTER and game_over:
                car_x = WIDTH // 2 - car_width // 2
                enemies = []
                enemy_speed = 5
                score = 0
                game_over = False
    screen.fill(RED)
    pygame.draw.rect(screen, GRAY, (70, 0, 360, HEIGHT))
    pygame.draw.line(screen, WHITE, (70, 0), (70, HEIGHT), 5)
    pygame.draw.line(screen, WHITE, (430, 0), (430, HEIGHT), 5)
    if not game_over:
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            car_x -= car_speed
        if keys[pygame.K_RIGHT]:
            car_x += car_speed
        if car_x < 80:
            car_x = 80
        if car_x > 370:
            car_x = 370
        line_y += enemy_speed
        if line_y >= 100:
            line_y = 0
        for y in range(-100, HEIGHT, 100):
            pygame.draw.rect(
                screen, WHITE,
                (247, y + line_y, 6, 50)
            )
        for enemy in enemies:
            enemy[1] += enemy_speed
            draw_car(enemy[0], enemy[1], enemy[2])
        player_rect = pygame.Rect(
            car_x, car_y, car_width, car_height
        )
        for enemy in enemies:
            enemy_rect = pygame.Rect(enemy[0], enemy[1], 50, 90)
            if player_rect.colliderect(enemy_rect):
                game_over = True
        for enemy in enemies[:]:
            if enemy[1] > HEIGHT:
                enemies.remove(enemy)
                score += 1
        enemy_speed = 5 + score // 5
        draw_car(car_x, car_y, RED)
    else:
        text = font.render("GAME OVER", True, WHITE)
        screen.blit(text,(WIDTH // 2 - text.get_width() // 2, 280))
        restart = font.render("Press R to Restart", True, YELLOW)
        screen.blit(restart,(WIDTH // 2 - restart.get_width() // 2, 350))
    score_text = font.render("Score: " + str(score), True, WHITE)
    screen.blit(score_text, (15, 15))
    pygame.display.update()
pygame.quit()
