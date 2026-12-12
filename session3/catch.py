import os
import random
import pygame

pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Cosmic Catch - Arcade Edition")
clock = pygame.time.Clock()

# --- Fonts ---
font_title = pygame.font.SysFont("arial", 54, bold=True)
font_large = pygame.font.SysFont("arial", 36, bold=True)
font_hud = pygame.font.SysFont("arial", 24, bold=True)
font_small = pygame.font.SysFont("arial", 20)

# --- High Score file (saved in the same folder as catch.py) ---
HIGHSCORE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "highscore.txt")


def load_high_score():
    try:
        with open(HIGHSCORE_FILE, "r") as f:
            return int(f.read().strip())
    except (FileNotFoundError, ValueError):
        return 0


def save_high_score(value):
    with open(HIGHSCORE_FILE, "w") as f:
        f.write(str(value))


# --- Background stars ---
stars = [
    [random.randint(0, WIDTH), random.randint(0, HEIGHT), random.uniform(0.4, 1.8), random.randint(1, 3)]
    for _ in range(70)
]


def spawn_item(level):
    roll = random.random()
    if roll < 0.16:
        kind = "gem"      # +3 points, faster
        size = 26
        speed = 5.5 + level * 0.45
    elif roll < 0.34:
        kind = "bomb"     # avoid!
        size = 28
        speed = 4.5 + level * 0.35
    else:
        kind = "orb"      # +1 point
        size = 30
        speed = 4.0 + level * 0.35

    rect = pygame.Rect(random.randint(20, WIDTH - size - 20), -size, size, size)
    return {"rect": rect, "kind": kind, "speed": min(speed, 11.5)}


def spawn_particles(x, y, color, count=14):
    new_particles = []
    for _ in range(count):
        new_particles.append({
            "x": x,
            "y": y,
            "vx": random.uniform(-4.5, 4.5),
            "vy": random.uniform(-5.5, -1.0),
            "life": random.randint(18, 32),
            "color": color,
            "size": random.randint(3, 6),
        })
    return new_particles


def draw_heart(surface, x, y, alive):
    color = (255, 75, 105) if alive else (70, 75, 95)
    pygame.draw.circle(surface, color, (x - 5, y), 6)
    pygame.draw.circle(surface, color, (x + 5, y), 6)
    pygame.draw.polygon(surface, color, [(x - 11, y + 2), (x + 11, y + 2), (x, y + 14)])


def draw_item(surface, item):
    r = item["rect"]
    cx, cy = r.center
    if item["kind"] == "orb":
        pygame.draw.circle(surface, (255, 180, 0), (cx, cy), r.width // 2 + 3, 2)
        pygame.draw.circle(surface, (255, 210, 40), (cx, cy), r.width // 2)
        pygame.draw.circle(surface, (255, 245, 180), (cx - 4, cy - 4), 4)
    elif item["kind"] == "gem":
        pts = [(cx, r.top), (r.right, cy), (cx, r.bottom), (r.left, cy)]
        pygame.draw.polygon(surface, (0, 235, 255), pts)
        pygame.draw.polygon(surface, (210, 255, 255), pts, 2)
    else:  # bomb
        pygame.draw.circle(surface, (230, 50, 70), (cx, cy), r.width // 2)
        pygame.draw.circle(surface, (255, 130, 140), (cx, cy), r.width // 2, 2)
        pygame.draw.line(surface, (255, 230, 120), (cx - 6, cy - 6), (cx + 6, cy + 6), 3)
        pygame.draw.line(surface, (255, 230, 120), (cx + 6, cy - 6), (cx - 6, cy + 6), 3)


def reset_game():
    return {
        "paddle": pygame.Rect(WIDTH // 2 - 60, HEIGHT - 52, 120, 18),
        "items": [spawn_item(1)],
        "particles": [],
        "popups": [],
        "score": 0,
        "lives": 3,
        "streak": 0,
        "spawn_timer": 0,
        "new_record": False,
        "flash_red": 0,
    }


high_score = load_high_score()
state = "start"  # "start", "playing", "game_over"
game = reset_game()

running = True
while running:
    # --- 1. EVENTS ---
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and state in ("start", "game_over"):
                game = reset_game()
                state = "playing"
            elif event.key == pygame.K_ESCAPE:
                running = False

    # --- 2. UPDATE ---
    # Drift background stars in all states
    for s in stars:
        s[1] += s[2]
        if s[1] > HEIGHT:
            s[0] = random.randint(0, WIDTH)
            s[1] = 0

    if state == "playing":
        level = 1 + game["score"] // 8
        paddle = game["paddle"]

        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            paddle.x -= 9
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            paddle.x += 9
        paddle.clamp_ip(screen.get_rect())

        # Spawn extra items as level increases
        game["spawn_timer"] += 1
        spawn_interval = max(34, 72 - level * 4)
        if game["spawn_timer"] >= spawn_interval:
            game["items"].append(spawn_item(level))
            game["spawn_timer"] = 0

        # Move items & check collisions
        for item in game["items"][:]:
            item["rect"].y += item["speed"]

            if paddle.colliderect(item["rect"]):
                cx, cy = item["rect"].center
                if item["kind"] == "bomb":
                    game["lives"] -= 1
                    game["streak"] = 0
                    game["flash_red"] = 12
                    game["particles"].extend(spawn_particles(cx, cy, (255, 70, 90), 18))
                    game["popups"].append({"text": "-1 LIFE", "x": cx, "y": cy, "color": (255, 90, 100), "life": 35})
                else:
                    pts = 3 if item["kind"] == "gem" else 1
                    game["score"] += pts
                    game["streak"] += 1
                    p_color = (0, 235, 255) if item["kind"] == "gem" else (255, 215, 60)
                    game["particles"].extend(spawn_particles(cx, cy, p_color, 15))
                    game["popups"].append({"text": f"+{pts}", "x": cx, "y": cy, "color": p_color, "life": 30})
                    if game["score"] > high_score:
                        high_score = game["score"]
                        save_high_score(high_score)
                        game["new_record"] = True
                game["items"].remove(item)

            elif item["rect"].top > HEIGHT:
                if item["kind"] == "orb":
                    game["lives"] -= 1
                    game["streak"] = 0
                    game["flash_red"] = 10
                game["items"].remove(item)

        # Update particles & popups
        for p in game["particles"][:]:
            p["x"] += p["vx"]
            p["y"] += p["vy"]
            p["vy"] += 0.18
            p["life"] -= 1
            if p["life"] <= 0:
                game["particles"].remove(p)

        for pop in game["popups"][:]:
            pop["y"] -= 1.4
            pop["life"] -= 1
            if pop["life"] <= 0:
                game["popups"].remove(pop)

        if game["flash_red"] > 0:
            game["flash_red"] -= 1

        if game["lives"] <= 0:
            state = "game_over"

    # --- 3. DRAW ---
    bg = (45, 16, 26) if game["flash_red"] > 0 else (14, 18, 36)
    screen.fill(bg)

    # Stars
    for sx, sy, _, radius in stars:
        pygame.draw.circle(screen, (150, 175, 220), (int(sx), int(sy)), radius)

    # Playing elements
    if state in ("playing", "game_over"):
        # Paddle glow + body + highlight
        paddle = game["paddle"]
        glow = pygame.Surface((paddle.width + 16, paddle.height + 16), pygame.SRCALPHA)
        pygame.draw.rect(glow, (0, 200, 255, 60), glow.get_rect(), border_radius=12)
        screen.blit(glow, (paddle.x - 8, paddle.y - 8))
        pygame.draw.rect(screen, (0, 195, 255), paddle, border_radius=9)
        pygame.draw.rect(screen, (180, 245, 255), (paddle.x + 8, paddle.y + 3, paddle.width - 16, 4), border_radius=3)

        for item in game["items"]:
            draw_item(screen, item)

        for p in game["particles"]:
            pygame.draw.circle(screen, p["color"], (int(p["x"]), int(p["y"])), p["size"])

        for pop in game["popups"]:
            txt = font_hud.render(pop["text"], True, pop["color"])
            screen.blit(txt, (pop["x"] - txt.get_width() // 2, pop["y"]))

        # Top HUD bar
        hud = pygame.Surface((WIDTH, 52), pygame.SRCALPHA)
        hud.fill((10, 14, 28, 195))
        screen.blit(hud, (0, 0))
        pygame.draw.line(screen, (45, 65, 110), (0, 52), (WIDTH, 52), 2)

        score_txt = font_hud.render(f"SCORE: {game['score']}", True, (255, 255, 255))
        best_txt = font_hud.render(f"BEST: {high_score}", True, (255, 215, 70))
        streak_txt = font_small.render(f"Streak: {game['streak']}", True, (110, 230, 255))
        screen.blit(score_txt, (18, 12))
        screen.blit(best_txt, (190, 12))
        screen.blit(streak_txt, (360, 15))

        for i in range(3):
            draw_heart(screen, WIDTH - 95 + i * 32, 20, i < game["lives"])

    # Start screen overlay
    if state == "start":
        card = pygame.Surface((540, 360), pygame.SRCALPHA)
        pygame.draw.rect(card, (20, 28, 54, 230), card.get_rect(), border_radius=20)
        pygame.draw.rect(card, (0, 200, 255, 180), card.get_rect(), 2, border_radius=20)
        screen.blit(card, (WIDTH // 2 - 270, HEIGHT // 2 - 180))

        title = font_title.render("COSMIC CATCH", True, (0, 220, 255))
        screen.blit(title, (WIDTH // 2 - title.get_width() // 2, 150))

        best = font_hud.render(f"HIGH SCORE: {high_score}", True, (255, 215, 70))
        screen.blit(best, (WIDTH // 2 - best.get_width() // 2, 222))

        legend = [
            ("Gold Orb = +1 pt (don't miss!)", (255, 215, 70)),
            ("Cyan Gem = +3 pts (bonus!)", (0, 235, 255)),
            ("Red Hazard = Avoid (-1 life)", (255, 95, 110)),
            ("Move: Left/Right Arrows or A/D", (200, 215, 240)),
        ]
        for idx, (line, col) in enumerate(legend):
            t = font_small.render(line, True, col)
            screen.blit(t, (WIDTH // 2 - t.get_width() // 2, 270 + idx * 30))

        prompt = font_hud.render("Press SPACE to Start", True, (110, 255, 170))
        screen.blit(prompt, (WIDTH // 2 - prompt.get_width() // 2, 415))

    # Game Over overlay
    if state == "game_over":
        dim = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        dim.fill((0, 0, 0, 145))
        screen.blit(dim, (0, 0))

        card = pygame.Surface((460, 280), pygame.SRCALPHA)
        pygame.draw.rect(card, (22, 26, 48, 240), card.get_rect(), border_radius=20)
        pygame.draw.rect(card, (255, 90, 110, 200), card.get_rect(), 2, border_radius=20)
        screen.blit(card, (WIDTH // 2 - 230, HEIGHT // 2 - 140))

        over = font_title.render("GAME OVER", True, (255, 95, 110))
        screen.blit(over, (WIDTH // 2 - over.get_width() // 2, 185))

        if game["new_record"]:
            rec = font_hud.render("NEW HIGH SCORE!", True, (255, 215, 70))
            screen.blit(rec, (WIDTH // 2 - rec.get_width() // 2, 250))

        s_line = font_large.render(f"Score: {game['score']}   Best: {high_score}", True, (255, 255, 255))
        screen.blit(s_line, (WIDTH // 2 - s_line.get_width() // 2, 295))

        again = font_hud.render("Press SPACE to Play Again", True, (110, 255, 170))
        screen.blit(again, (WIDTH // 2 - again.get_width() // 2, 370))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()