import pygame
import random

# Initialize pygame
pygame.init()

# Screen settings
WIDTH = 800
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Shooter")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)

# Clock
clock = pygame.time.Clock()

# Fonts
font = pygame.font.SysFont("Arial", 30)

# Player settings
player_width = 50
player_height = 50

player_x = WIDTH // 2
player_y = HEIGHT - 80

player_speed = 7

# Bullet settings
bullets = []
bullet_speed = 10

# Enemy settings
enemies = []
enemy_width = 50
enemy_height = 50
enemy_speed = 4

# Score
score = 0

# Game over
game_over = False


# Create enemy
def create_enemy():
    enemy_x = random.randint(0, WIDTH - enemy_width)
    enemy_y = random.randint(-100, -40)

    enemy = pygame.Rect(enemy_x, enemy_y,
                        enemy_width, enemy_height)

    enemies.append(enemy)


# Draw player
def draw_player():
    pygame.draw.rect(
        screen,
        WHITE,
        (player_x, player_y,
         player_width, player_height)
    )


# Draw bullets
def draw_bullets():
    for bullet in bullets:
        pygame.draw.rect(screen, RED, bullet)


# Draw enemies
def draw_enemies():
    for enemy in enemies:
        pygame.draw.rect(screen, (0, 255, 0), enemy)


# Show score
def show_score():
    text = font.render(
        f"Score: {score}",
        True,
        WHITE
    )

    screen.blit(text, (10, 10))


# Main game loop
running = True

spawn_timer = 0

while running:

    clock.tick(60)

    screen.fill(BLACK)

    # Events
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        # Shoot bullet
        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_SPACE:

                bullet = pygame.Rect(
                    player_x + player_width // 2 - 5,
                    player_y,
                    10,
                    20
                )

                bullets.append(bullet)

    # Player movement
    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        player_x -= player_speed

    if keys[pygame.K_RIGHT]:
        player_x += player_speed

    # Boundary checking
    if player_x < 0:
        player_x = 0

    if player_x > WIDTH - player_width:
        player_x = WIDTH - player_width

    # Bullet movement
    for bullet in bullets:
        bullet.y -= bullet_speed

    bullets = [b for b in bullets if b.y > 0]

    # Enemy spawning
    spawn_timer += 1

    if spawn_timer > 30:
        create_enemy()
        spawn_timer = 0

    # Enemy movement
    for enemy in enemies:
        enemy.y += enemy_speed

    # Collision detection
    for enemy in enemies[:]:

        # Bullet hit
        for bullet in bullets[:]:

            if enemy.colliderect(bullet):

                enemies.remove(enemy)

                if bullet in bullets:
                    bullets.remove(bullet)

                score += 1
                break

        # Enemy reaches player
        if enemy.y > HEIGHT:
            game_over = True

    # Draw everything
    draw_player()
    draw_bullets()
    draw_enemies()
    show_score()

    # Game over screen
    if game_over:

        over_text = font.render(
            "GAME OVER",
            True,
            RED
        )

        screen.blit(
            over_text,
            (WIDTH // 2 - 100, HEIGHT // 2)
        )

        pygame.display.update()

        pygame.time.delay(3000)

        running = False

    pygame.display.update()

pygame.quit()