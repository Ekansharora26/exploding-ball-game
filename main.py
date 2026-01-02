import pygame
import os
from ball import Ball
from explosion import explode

pygame.init()

# ---------------- Screen ---------------- #
WIDTH, HEIGHT = 900, 520
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Exploding Ball 💥")
clock = pygame.time.Clock()

# ---------------- Colors ---------------- #
BG = (18, 18, 28)
PANEL = (30, 30, 46)
ACCENT = (120, 140, 255)
TEXT = (235, 235, 245)
SUB = (180, 180, 200)
DANGER = (255, 90, 90)

# ---------------- Fonts ---------------- #
TITLE = pygame.font.SysFont("segoeui", 64, bold=True)
FONT = pygame.font.SysFont("segoeui", 32)
SMALL = pygame.font.SysFont("segoeui", 22)

# ---------------- Game States ---------------- #
MENU, PLAYING, GAME_OVER = "menu", "playing", "game_over"
state = MENU

# ---------------- Difficulty Config ---------------- #
DIFFICULTIES = {
    "Easy":   {"speed": 0.9, "spawn": 6, "max": 6},
    "Normal": {"speed": 1.0, "spawn": 5, "max": 7},
    "Hard":   {"speed": 1.25, "spawn": 4, "max": 9}
}
difficulty = "Normal"

# ---------------- High Score ---------------- #
HIGHSCORE_FILE = "highscore.txt"

def load_highscore():
    if not os.path.exists(HIGHSCORE_FILE):
        return 0
    try:
        with open(HIGHSCORE_FILE, "r") as f:
            return int(f.read())
    except:
        return 0

def save_highscore(score):
    with open(HIGHSCORE_FILE, "w") as f:
        f.write(str(score))

best_score = load_highscore()

# ---------------- UI Helpers ---------------- #
def draw_panel(rect):
    pygame.draw.rect(screen, PANEL, rect, border_radius=16)

def draw_button(text, rect, active=True):
    color = ACCENT if active else (120, 120, 140)
    pygame.draw.rect(screen, color, rect, border_radius=14)
    t = SMALL.render(text, True, BG)
    screen.blit(t, t.get_rect(center=rect.center))

# ---------------- Game Data ---------------- #
particles = []
balls = []
score = level = 0
next_spawn = 0
MAX_BALLS = 7
SPAWN_STEP = 5
SPEED_SCALE = 1.0

# ---------------- Reset Game ---------------- #
def reset_game():
    global balls, score, level, next_spawn, state
    global MAX_BALLS, SPAWN_STEP, SPEED_SCALE

    cfg = DIFFICULTIES[difficulty]
    SPEED_SCALE = cfg["speed"]
    SPAWN_STEP = cfg["spawn"]
    MAX_BALLS = cfg["max"]

    balls = [Ball(SPEED_SCALE)]
    particles.clear()
    score, level = 0, 1
    next_spawn = SPAWN_STEP
    state = PLAYING

# ---------------- Game Loop ---------------- #
running = True
while running:
    clock.tick(60)
    screen.fill(BG)

    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            running = False

        # -------- MENU INPUT -------- #
        if state == MENU and e.type == pygame.MOUSEBUTTONDOWN:
            if easy_btn.collidepoint(e.pos):
                difficulty = "Easy"
            elif normal_btn.collidepoint(e.pos):
                difficulty = "Normal"
            elif hard_btn.collidepoint(e.pos):
                difficulty = "Hard"
            elif start_btn.collidepoint(e.pos):
                reset_game()

        # -------- PLAYING INPUT -------- #
        if state == PLAYING and e.type == pygame.MOUSEBUTTONDOWN:
            mx, my = e.pos
            for b in balls[:]:
                if b.is_hit(mx, my):
                    score += 1
                    explode(particles, b.x, b.y)
                    balls.remove(b)
                    balls.append(Ball(SPEED_SCALE + level * 0.15))
                    break

        # -------- GAME OVER INPUT -------- #
        if state == GAME_OVER:
            if e.type == pygame.KEYDOWN:
                if e.key == pygame.K_r:
                    reset_game()
                if e.key == pygame.K_ESCAPE:
                    state = MENU

            if e.type == pygame.MOUSEBUTTONDOWN:
                if restart_btn.collidepoint(e.pos):
                    reset_game()
                if quit_btn.collidepoint(e.pos):
                    state = MENU

    # ================= MENU ================= #
    if state == MENU:
        panel = pygame.Rect(WIDTH//2 - 240, HEIGHT//2 - 170, 480, 320)
        draw_panel(panel)

        screen.blit(TITLE.render("Exploding Ball", True, TEXT),
                    (panel.centerx - 210, panel.y + 25))

        screen.blit(SMALL.render(f"Best Score: {best_score}", True, SUB),
                    (panel.centerx - 70, panel.y + 95))

        easy_btn   = pygame.Rect(panel.centerx - 150, panel.y + 130, 90, 40)
        normal_btn = pygame.Rect(panel.centerx - 45,  panel.y + 130, 90, 40)
        hard_btn   = pygame.Rect(panel.centerx + 60,  panel.y + 130, 90, 40)

        draw_button("Easy", easy_btn, difficulty == "Easy")
        draw_button("Normal", normal_btn, difficulty == "Normal")
        draw_button("Hard", hard_btn, difficulty == "Hard")

        start_btn = pygame.Rect(panel.centerx - 120, panel.y + 190, 240, 50)
        draw_button("START GAME", start_btn)

    # ================= PLAYING ================= #
    elif state == PLAYING:
        if score >= next_spawn and len(balls) < MAX_BALLS:
            level += 1
            balls.append(Ball(SPEED_SCALE + level * 0.15))
            next_spawn += SPAWN_STEP

        if len(balls) >= MAX_BALLS:
            if score > best_score:
                best_score = score
                save_highscore(best_score)
            state = GAME_OVER

        for b in balls:
            b.update()
            b.draw(screen)

        for p in particles[:]:
            p.update()
            p.draw(screen)
            if p.life <= 0:
                particles.remove(p)

        screen.blit(SMALL.render(f"Score: {score}", True, TEXT), (20, 15))
        screen.blit(SMALL.render(f"Level: {level}", True, SUB), (20, 40))

    # ================= GAME OVER ================= #
    else:
        panel = pygame.Rect(WIDTH//2 - 240, HEIGHT//2 - 170, 480, 320)
        draw_panel(panel)

        screen.blit(TITLE.render("Game Over", True, DANGER),
                    (panel.centerx - 160, panel.y + 30))

        screen.blit(FONT.render(f"Final Score: {score}", True, TEXT),
                    (panel.centerx - 120, panel.y + 110))

        screen.blit(SMALL.render(f"Best Score: {best_score}", True, SUB),
                    (panel.centerx - 90, panel.y + 145))

        restart_btn = pygame.Rect(panel.centerx - 120, panel.y + 185, 240, 45)
        quit_btn = pygame.Rect(panel.centerx - 120, panel.y + 240, 240, 40)

        draw_button("RESTART", restart_btn)
        pygame.draw.rect(screen, (120, 120, 140), quit_btn, border_radius=12)
        screen.blit(SMALL.render("MAIN MENU", True, BG),
                    SMALL.render("MAIN MENU", True, BG).get_rect(center=quit_btn.center))

    pygame.display.update()

pygame.quit()
