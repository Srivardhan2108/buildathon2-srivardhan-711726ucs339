"""
Star Blaster — Buildathon 2 Pygame Project
Fly your ship with Arrow keys (or WASD) and press SPACE to shoot asteroids!

Run (terminal inside the project-pygame folder):
    python game.py
"""
import os
import random

import pygame

# ---------- Setup ----------
pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Star Blaster")
clock = pygame.time.Clock()
font = pygame.font.SysFont("arial", 28, bold=True)
small_font = pygame.font.SysFont("arial", 22)
big_font = pygame.font.SysFont("arial", 68, bold=True)

# Colours (R, G, B)
BG = (12, 16, 32)
WHITE = (255, 255, 255)
PLAYER_COLOR = (80, 210, 255)
LASER_COLOR = (100, 255, 180)
ROCK_COLOR = (235, 95, 95)
GOLD = (255, 215, 60)

PLAYER_SPEED = 7
HIGHSCORE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "highscore.txt")

stars = [
    [random.randint(0, WIDTH), random.randint(0, HEIGHT), random.uniform(0.6, 2.2), random.randint(1, 2)]
    for _ in range(75)
]


def load_high_score():
    try:
        with open(HIGHSCORE_FILE, "r") as f:
            return int(f.read().strip())
    except (FileNotFoundError, ValueError):
        return 0


def save_high_score(value):
    with open(HIGHSCORE_FILE, "w") as f:
        f.write(str(value))


def spawn_explosion(x, y, color, count=14):
    for _ in range(count):
        particles.append({
            "x": x,
            "y": y,
            "vx": random.uniform(-4.5, 4.5),
            "vy": random.uniform(-4.5, 4.5),
            "life": random.randint(16, 28),
            "color": color,
            "size": random.randint(2, 5),
        })


def draw_heart(surface, x, y, alive):
    color = (255, 75, 105) if alive else (65, 70, 90)
    pygame.draw.circle(surface, color, (x - 5, y), 6)
    pygame.draw.circle(surface, color, (x + 5, y), 6)
    pygame.draw.polygon(surface, color, [(x - 11, y + 2), (x + 11, y + 2), (x, y + 14)])


def draw_ship(surface, rect, invincible):
    if invincible > 0 and (invincible // 4) % 2 == 0:
        return  # blink while briefly invincible
    cx, cy = rect.center
    # Ship body (triangle) + wings + cockpit
    body = [(cx, rect.top), (rect.right, rect.bottom), (cx, rect.bottom - 10), (rect.left, rect.bottom)]
    pygame.draw.polygon(surface, PLAYER_COLOR, body)
    pygame.draw.polygon(surface, WHITE, body, 2)
    pygame.draw.circle(surface, GOLD, (cx, cy + 2), 6)


def reset_game():
    """Set every game variable back to its starting value (start and restart)."""
    global player, score, lives, bullets, rocks, bonuses, particles
    global rock_timer, shoot_cooldown, invincible, new_record
    player = pygame.Rect(WIDTH // 2 - 24, HEIGHT - 90, 48, 46)
    score = 0
    lives = 3
    bullets = []
    rocks = []
    bonuses = []
    particles = []
    rock_timer = 0
    shoot_cooldown = 0
    invincible = 0
    new_record = False


def draw_text(text, the_font, color, center_y):
    """Draw text centred horizontally at height center_y."""
    surface = the_font.render(text, True, color)
    screen.blit(surface, surface.get_rect(center=(WIDTH // 2, center_y)))


high_score = load_high_score()
reset_game()
state = "start"
running = True

# ---------- Game loop ----------
while running:
    # ===== 1. EVENTS =====
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            if state in ("start", "game_over"):
                reset_game()
                state = "playing"
            elif state == "playing" and shoot_cooldown == 0:
                bullets.append(pygame.Rect(player.centerx - 3, player.top - 12, 6, 16))
                shoot_cooldown = 10

    # ===== 2. UPDATE =====
    for s in stars:
        s[1] += s[2]
        if s[1] > HEIGHT:
            s[0] = random.randint(0, WIDTH)
            s[1] = 0

    if state == "playing":
        level = 1 + score // 80
        if shoot_cooldown > 0:
            shoot_cooldown -= 1
        if invincible > 0:
            invincible -= 1

        # Move ship
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            player.x -= PLAYER_SPEED
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            player.x += PLAYER_SPEED
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            player.y -= PLAYER_SPEED
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            player.y += PLAYER_SPEED
        player.clamp_ip(pygame.Rect(0, 56, WIDTH, HEIGHT - 56))

        # Spawn asteroids (and occasional gold bonus stars)
        rock_timer += 1
        spawn_delay = max(18, 48 - level * 3)
        if rock_timer >= spawn_delay:
            size = random.randint(28, 48)
            speed = random.uniform(3.0, 4.8) + level * 0.35
            rocks.append({
                "rect": pygame.Rect(random.randint(10, WIDTH - size - 10), -size, size, size),
                "speed": min(speed, 9.5),
            })
            if random.random() < 0.14:
                bonuses.append(pygame.Rect(random.randint(20, WIDTH - 44), -24, 24, 24))
            rock_timer = 0

        # Move bullets
        for b in bullets[:]:
            b.y -= 11
            if b.bottom < 0:
                bullets.remove(b)

        # Move asteroids & check collisions
        for r in rocks[:]:
            r["rect"].y += r["speed"]

            # Bullet hits asteroid
            hit = False
            for b in bullets[:]:
                if b.colliderect(r["rect"]):
                    bullets.remove(b)
                    rocks.remove(r)
                    score += 10
                    spawn_explosion(r["rect"].centerx, r["rect"].centery, ROCK_COLOR)
                    if score > high_score:
                        high_score = score
                        save_high_score(high_score)
                        new_record = True
                    hit = True
                    break
            if hit:
                continue

            # Asteroid hits player
            if invincible == 0 and player.colliderect(r["rect"]):
                rocks.remove(r)
                lives -= 1
                invincible = 65
                spawn_explosion(player.centerx, player.centery, GOLD, 18)
                if lives <= 0:
                    state = "game_over"
                continue

            if r["rect"].top > HEIGHT:
                rocks.remove(r)

        # Move bonus stars
        for star in bonuses[:]:
            star.y += 4
            if player.colliderect(star):
                bonuses.remove(star)
                score += 25
                spawn_explosion(star.centerx, star.centery, GOLD, 12)
                if score > high_score:
                    high_score = score
                    save_high_score(high_score)
                    new_record = True
            elif star.top > HEIGHT:
                bonuses.remove(star)

        # Update particles
        for p in particles[:]:
            p["x"] += p["vx"]
            p["y"] += p["vy"]
            p["life"] -= 1
            if p["life"] <= 0:
                particles.remove(p)

    # ===== 3. DRAW =====
    screen.fill(BG)
    for sx, sy, _, rad in stars:
        pygame.draw.circle(screen, (150, 175, 220), (int(sx), int(sy)), rad)

    if state == "start":
        draw_text("STAR BLASTER", big_font, PLAYER_COLOR, 190)
        draw_text(f"HIGH SCORE: {high_score}", font, GOLD, 265)
        draw_text("Arrow keys / WASD to move  |  SPACE to shoot", small_font, WHITE, 330)
        draw_text("Shoot red asteroids (+10) & grab gold stars (+25)", small_font, (190, 210, 240), 370)
        draw_text("Press SPACE to start", font, LASER_COLOR, 440)

    elif state == "playing":
        for b in bullets:
            pygame.draw.rect(screen, LASER_COLOR, b, border_radius=3)

        for r in rocks:
            pygame.draw.ellipse(screen, ROCK_COLOR, r["rect"])
            pygame.draw.ellipse(screen, (255, 170, 170), r["rect"], 2)

        for star in bonuses:
            cx, cy = star.center
            pts = [(cx, star.top), (star.right, cy), (cx, star.bottom), (star.left, cy)]
            pygame.draw.polygon(screen, GOLD, pts)

        for p in particles:
            pygame.draw.circle(screen, p["color"], (int(p["x"]), int(p["y"])), p["size"])

        draw_ship(screen, player, invincible)

        # Top HUD bar
        hud = pygame.Surface((WIDTH, 52), pygame.SRCALPHA)
        hud.fill((8, 12, 24, 200))
        screen.blit(hud, (0, 0))
        pygame.draw.line(screen, (45, 65, 110), (0, 52), (WIDTH, 52), 2)

        screen.blit(font.render(f"SCORE: {score}", True, WHITE), (16, 10))
        screen.blit(font.render(f"BEST: {high_score}", True, GOLD), (220, 10))
        for i in range(3):
            draw_heart(screen, WIDTH - 95 + i * 32, 20, i < lives)

    else:  # game_over
        draw_text("GAME OVER", big_font, ROCK_COLOR, 200)
        if new_record:
            draw_text("NEW HIGH SCORE!", font, GOLD, 270)
        draw_text(f"Score: {score}   |   Best: {high_score}", font, WHITE, 325)
        draw_text("Press SPACE to play again", font, LASER_COLOR, 400)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()