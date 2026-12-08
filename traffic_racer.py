import random
import pygame

# Initialize Pygame
pygame.init()

# Screen & Window Settings
WIDTH, HEIGHT = 480, 720
FPS = 60
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("ABUZAR - Traffic Racer")
clock = pygame.time.Clock()

# Colors
GRASS_COLOR = (6, 78, 59)
ROAD_COLOR = (30, 41, 59)
CURB_RED = (239, 68, 68)
CURB_WHITE = (248, 250, 252)
LINE_COLOR = (226, 232, 240)
GOLD = (250, 204, 21)
CYAN = (56, 189, 248)
WHITE = (255, 255, 255)
DARK_BG = (15, 23, 42)

# Road Geometry
ROAD_LEFT = 65
ROAD_RIGHT = WIDTH - 65
ROAD_WIDTH = ROAD_RIGHT - ROAD_LEFT
LANES = 4
LANE_WIDTH = ROAD_WIDTH // LANES

# Fonts
font_title = pygame.font.SysFont("segoeui", 38, bold=True)
font_hud = pygame.font.SysFont("segoeui", 20, bold=True)
font_small = pygame.font.SysFont("segoeui", 16)

ENEMY_COLORS = [
    (100, 116, 139),
    (234, 179, 8),
    (139, 92, 246),
    (236, 72, 153),
    (20, 184, 166),
    (249, 115, 22),
]


def draw_car(surface, x, y, w, h, color, is_player=False, boosting=False):
    # Shadow
    pygame.draw.rect(surface, (10, 15, 25), (x + 4, y + 6, w, h), border_radius=10)

    # Nitro exhaust flame
    if is_player and boosting:
        flame_color = CYAN if random.random() > 0.4 else GOLD
        flame_len = random.randint(18, 32)
        pygame.draw.polygon(
            surface,
            flame_color,
            [(x + 10, y + h), (x + w // 2, y + h + flame_len), (x + w - 10, y + h)],
        )

    # Main chassis
    pygame.draw.rect(surface, color, (x, y, w, h), border_radius=10)

    # Center racing stripe
    pygame.draw.rect(surface, (255, 255, 255), (x + w // 2 - 3, y + 3, 6, h - 6))

    # Windshield & rear glass
    pygame.draw.rect(surface, DARK_BG, (x + 6, y + 16, w - 12, 18), border_radius=4)
    pygame.draw.rect(surface, DARK_BG, (x + 7, y + h - 24, w - 14, 12), border_radius=3)

    # Headlights / Taillights
    light_color = (254, 240, 138) if is_player else (248, 113, 113)
    pygame.draw.rect(surface, light_color, (x + 5, y + 2, 8, 4))
    pygame.draw.rect(surface, light_color, (x + w - 13, y + 2, 8, 4))


def draw_road(surface, offset):
    surface.fill(GRASS_COLOR)
    pygame.draw.rect(surface, ROAD_COLOR, (ROAD_LEFT, 0, ROAD_WIDTH, HEIGHT))

    # Animated red/white curbs
    curb_h = 24
    for y in range(-curb_h * 2, HEIGHT + curb_h * 2, curb_h):
        draw_y = y + int(offset % (curb_h * 2))
        is_red = ((y // curb_h) % 2) == 0
        c = CURB_RED if is_red else CURB_WHITE
        pygame.draw.rect(surface, c, (ROAD_LEFT - 10, draw_y, 10, curb_h))
        pygame.draw.rect(surface, c, (ROAD_RIGHT, draw_y, 10, curb_h))

    # Dashed lane dividers
    dash_h = 26
    gap_h = 26
    period = dash_h + gap_h
    for i in range(1, LANES):
        lx = ROAD_LEFT + i * LANE_WIDTH
        for y in range(-period, HEIGHT + period, period):
            draw_y = y + int(offset % period)
            pygame.draw.rect(surface, LINE_COLOR, (lx - 2, draw_y, 4, dash_h))


def main():
    car_w, car_h = 44, 78
    player_rect = pygame.Rect(WIDTH // 2 - car_w // 2, HEIGHT - 130, car_w, car_h)
    player_vx = 0.0
    nitro = 100.0

    base_speed = 6.0
    road_offset = 0.0
    score = 0
    best_score = 0
    frame = 0
    game_over = False

    enemies = []
    pickups = []

    def reset():
        nonlocal player_vx, nitro, road_offset, score, frame, game_over, enemies, pickups
        player_rect.x = WIDTH // 2 - car_w // 2
        player_vx = 0.0
        nitro = 100.0
        road_offset = 0.0
        score = 0
        frame = 0
        game_over = False
        enemies = []
        pickups = []

    running = True
    while running:
        clock.tick(FPS)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN and game_over:
                if event.key in (pygame.K_RETURN, pygame.K_SPACE, pygame.K_r):
                    reset()

        keys = pygame.key.get_pressed()

        if not game_over:
            frame += 1
            boosting = (keys[pygame.K_SPACE] or keys[pygame.K_LSHIFT]) and nitro > 1.0
            if boosting:
                nitro = max(0.0, nitro - 0.65)
            else:
                nitro = min(100.0, nitro + 0.15)

            speed_ramp = min(5.5, score / 1500.0)
            current_speed = (base_speed + speed_ramp) * (1.55 if boosting else 1.0)
            road_offset += current_speed

            # Smooth steering
            if keys[pygame.K_LEFT] or keys[pygame.K_a]:
                player_vx -= 0.9
            if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
                player_vx += 0.9

            player_vx *= 0.86
            player_rect.x += int(round(player_vx))

            if player_rect.left < ROAD_LEFT + 4:
                player_rect.left = ROAD_LEFT + 4
                player_vx = 0.0
            if player_rect.right > ROAD_RIGHT - 4:
                player_rect.right = ROAD_RIGHT - 4
                player_vx = 0.0

            # Spawn traffic
            spawn_interval = max(32, 62 - int(score / 300))
            if frame % spawn_interval == 0:
                lane = random.randrange(LANES)
                ex = ROAD_LEFT + lane * LANE_WIDTH + (LANE_WIDTH - car_w) // 2
                if not any(abs(e["rect"].x - ex) < 35 and e["rect"].y < 140 for e in enemies):
                    enemies.append({
                        "rect": pygame.Rect(ex, -car_h - 10, car_w, car_h),
                        "speed": base_speed * random.uniform(0.45, 0.72),
                        "color": random.choice(ENEMY_COLORS),
                    })

            # Spawn coins & nitro cells
            if frame % 95 == 0:
                lane = random.randrange(LANES)
                px = ROAD_LEFT + lane * LANE_WIDTH + LANE_WIDTH // 2
                ptype = "nitro" if random.random() < 0.35 else "coin"
                pickups.append({
                    "rect": pygame.Rect(px - 13, -30, 26, 26),
                    "type": ptype,
                })

            # Update pickups
            hitbox = player_rect.inflate(-8, -8)
            for pk in pickups[:]:
                pk["rect"].y += int(current_speed * 0.92)
                if hitbox.colliderect(pk["rect"]):
                    if pk["type"] == "nitro":
                        nitro = min(100.0, nitro + 38.0)
                    else:
                        score += 100
                    pickups.remove(pk)
                elif pk["rect"].top > HEIGHT + 30:
                    pickups.remove(pk)

            # Update enemy traffic
            for e in enemies[:]:
                e["rect"].y += int(current_speed - e["speed"] * 0.45)
                if hitbox.colliderect(e["rect"].inflate(-8, -8)):
                    game_over = True
                    best_score = max(best_score, score)
                elif e["rect"].top > HEIGHT + 40:
                    enemies.remove(e)
                    score += 25

            if frame % 5 == 0:
                score += 3 if boosting else 1

        # Render Frame
        draw_road(screen, road_offset)

        for pk in pickups:
            color = CYAN if pk["type"] == "nitro" else GOLD
            pygame.draw.circle(screen, color, pk["rect"].center, 13)
            pygame.draw.circle(screen, WHITE, pk["rect"].center, 13, 2)

        for e in enemies:
            draw_car(screen, e["rect"].x, e["rect"].y, car_w, car_h, e["color"])

        boosting_now = (keys[pygame.K_SPACE] or keys[pygame.K_LSHIFT]) and nitro > 1.0 and not game_over
        draw_car(screen, player_rect.x, player_rect.y, car_w, car_h, (239, 68, 68), is_player=True, boosting=boosting_now)

        # HUD Bar
        pygame.draw.rect(screen, DARK_BG, (12, 12, WIDTH - 24, 52), border_radius=12)
        score_surf = font_hud.render(f"SCORE: {score}", True, WHITE)
        speed_kmh = int((base_speed + min(5.5, score / 1500.0)) * (1.55 if boosting_now else 1.0) * 24)
        speed_surf = font_hud.render(f"{speed_kmh} KM/H", True, GOLD)
        screen.blit(score_surf, (26, 25))
        screen.blit(speed_surf, (185, 25))

        # Nitro Gauge
        pygame.draw.rect(screen, (51, 65, 85), (WIDTH - 135, 28, 105, 18), border_radius=6)
        pygame.draw.rect(screen, CYAN, (WIDTH - 135, 28, int(105 * (nitro / 100.0)), 18), border_radius=6)

        if game_over:
            overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
            overlay.fill((7, 11, 20, 210))
            screen.blit(overlay, (0, 0))

            t1 = font_title.render("CRASHED!", True, CURB_RED)
            t2 = font_hud.render(f"Final Score: {score}  |  Best: {best_score}", True, WHITE)
            t3 = font_small.render("Press SPACE or ENTER to Race Again", True, CYAN)
            screen.blit(t1, (WIDTH // 2 - t1.get_width() // 2, HEIGHT // 2 - 70))
            screen.blit(t2, (WIDTH // 2 - t2.get_width() // 2, HEIGHT // 2 - 10))
            screen.blit(t3, (WIDTH // 2 - t3.get_width() // 2, HEIGHT // 2 + 35))

        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()
