
import pygame

pygame.init()

# -------------------------
# 1. Window
# -------------------------

WIDTH = 700
HEIGHT = 700

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Nine Men's Morris")

clock = pygame.time.Clock()

font = pygame.font.SysFont("arial", 24)
small_font = pygame.font.SysFont("arial", 17)

# Colors
BACKGROUND = (35, 30, 25)
BOARD = (190, 125, 65)
WHITE = (245, 245, 235)
BLACK = (25, 25, 25)
RED = (220, 55, 55)
BLUE = (55, 130, 230)
GOLD = (255, 210, 60)

# -------------------------
# 2. Board positions
# -------------------------

rings = [
    [(90,90), (300,90), (510,90), (510,300),
     (510,510), (300,510), (90,510), (90,300)],

    [(170,170), (300,170), (430,170), (430,300),
     (430,430), (300,430), (170,430), (170,300)],

    [(240,240), (300,240), (360,240), (360,300),
     (360,360), (300,360), (240,360), (240,300)]
]

positions = [p for ring in rings for p in ring]

# -------------------------
# 3. Connections
# -------------------------

adj = [set() for _ in range(24)]

for r in range(3):
    for i in range(8):
        a = r * 8 + i
        b = r * 8 + (i + 1) % 8

        adj[a].add(b)
        adj[b].add(a)

for r in range(2):
    for i in [1, 3, 5, 7]:
        a = r * 8 + i
        b = (r + 1) * 8 + i

        adj[a].add(b)
        adj[b].add(a)

# -------------------------
# 4. Mills
# -------------------------

mills = []

for r in range(3):
    base = r * 8

    mills.extend([
        (base, base+1, base+2),
        (base+2, base+3, base+4),
        (base+4, base+5, base+6),
        (base+6, base+7, base)
    ])

for i in [1, 3, 5, 7]:
    mills.append((i, 8+i, 16+i))

# -------------------------
# 5. Game variables
# -------------------------

pieces = [None] * 24

current = 1

placed = {
    1: 0,
    -1: 0
}

selected = None
pending_capture = False
game_over = False

message = "Player 1: Place a piece"

# -------------------------
# 6. Restart game
# -------------------------

def restart_game():

    global pieces, current, placed
    global selected, pending_capture
    global game_over, message

    pieces = [None] * 24

    current = 1

    placed = {
        1: 0,
        -1: 0
    }

    selected = None
    pending_capture = False
    game_over = False

    message = "Player 1: Place a piece"

# -------------------------
# 7. Check a mill
# -------------------------

def in_mill(pos, player):

    for mill in mills:

        if pos in mill:

            if all(pieces[i] == player for i in mill):
                return True

    return False

# -------------------------
# 8. Check removable pieces
# -------------------------

def can_remove(pos, player):

    opponent_positions = [
        i for i in range(24)
        if pieces[i] == player
    ]

    all_in_mills = all(
        in_mill(i, player)
        for i in opponent_positions
    )

    return not in_mill(pos, player) or all_in_mills

# -------------------------
# 9. Check possible movement
# -------------------------

def can_move(player):

    own = [
        i for i in range(24)
        if pieces[i] == player
    ]

    empty = [
        i for i in range(24)
        if pieces[i] is None
    ]

    if len(own) == 3:
        return len(empty) > 0

    for pos in own:
        for neighbor in adj[pos]:

            if pieces[neighbor] is None:
                return True

    return False

# -------------------------
# 10. Switch turn
# -------------------------

def switch_turn():

    global current, selected, game_over, message

    selected = None
    current *= -1

    if placed[1] == 9 and placed[-1] == 9:

        count = pieces.count(current)

        if count < 3 or not can_move(current):

            game_over = True
            winner = 1 if current == -1 else 2
            message = "Player " + str(winner) + " WINS!"
            return

    if placed[current] < 9:
        message = "Place a piece"
    else:
        message = "Move a piece"

# -------------------------
# 11. Mouse click
# -------------------------

def handle_click(mouse_pos):

    global selected, pending_capture
    global message, game_over

    if game_over:
        return

    clicked = None

    for i, pos in enumerate(positions):

        dx = mouse_pos[0] - pos[0]
        dy = mouse_pos[1] - pos[1]

        if dx*dx + dy*dy < 25*25:
            clicked = i
            break

    if clicked is None:
        return

    opponent = -current

    # Remove opponent piece

    if pending_capture:

        if pieces[clicked] == opponent:

            if can_remove(clicked, opponent):

                pieces[clicked] = None
                pending_capture = False

                if placed[1] == 9 and placed[-1] == 9:
                    if pieces.count(opponent) < 3:

                        game_over = True
                        winner = 1 if current == 1 else 2
                        message = "Player " + str(winner) + " WINS!"
                        return

                switch_turn()

        return

    # Placement stage

    if placed[current] < 9:

        if pieces[clicked] is None:

            pieces[clicked] = current
            placed[current] += 1

            if in_mill(clicked, current):

                pending_capture = True
                message = "Mill! Remove opponent piece"

            else:
                switch_turn()

        return

    # Movement stage

    if selected is None:

        if pieces[clicked] == current:

            selected = clicked
            message = "Select an empty connected point"

    else:

        if pieces[clicked] == current:

            selected = clicked

        elif pieces[clicked] is None:

            flying = pieces.count(current) == 3

            if clicked in adj[selected] or flying:

                pieces[clicked] = current
                pieces[selected] = None

                selected = None

                if in_mill(clicked, current):

                    pending_capture = True
                    message = "Mill! Remove opponent piece"

                else:
                    switch_turn()

# -------------------------
# 12. Draw board
# -------------------------

def draw_board():

    for i in range(24):

        for j in adj[i]:

            if j > i:

                pygame.draw.line(
                    screen,
                    BOARD,
                    positions[i],
                    positions[j],
                    5
                )

    pygame.draw.circle(
        screen, BOARD, (300, 300), 13, 3
    )

    for i, pos in enumerate(positions):

        pygame.draw.circle(
            screen, WHITE, pos, 12
        )

        pygame.draw.circle(
            screen, BLACK, pos, 9
        )

        if selected == i:

            pygame.draw.circle(
                screen, GOLD, pos, 17, 3
            )

# -------------------------
# 13. Draw pieces
# -------------------------

def draw_pieces():

    for i, pos in enumerate(positions):

        if pieces[i] == 1:
            color = RED

        elif pieces[i] == -1:
            color = BLUE

        else:
            continue

        pygame.draw.circle(
            screen, color, pos, 16
        )

        pygame.draw.circle(
            screen, WHITE, pos, 16, 2
        )

# -------------------------
# 14. Main game loop
# -------------------------

running = True

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        # Restart with R

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_RETURN:
                restart_game()

        if event.type == pygame.MOUSEBUTTONDOWN:

            if event.button == 1:
                handle_click(event.pos)

    # Background

    screen.fill(BACKGROUND)

    # Draw board

    draw_board()

    # Draw pieces

    draw_pieces()

    # Information

    if game_over:

        status = message + "  |  Press R to Restart"

    elif pending_capture:

        status = message

    else:

        player = 1 if current == 1 else 2
        status = "Player " + str(player) + " | " + message

    text = font.render(status, True, WHITE)

    screen.blit(text, (25, 570))

    # Player scores

    p1 = small_font.render(
        "Player 1 (RED): " + str(placed[1]) + "/9",
        True,
        RED
    )

    p2 = small_font.render(
        "Player 2 (BLUE): " + str(placed[-1]) + "/9",
        True,
        BLUE
    )

    screen.blit(p1, (80, 625))
    screen.blit(p2, (380, 625))

    pygame.display.update()

    clock.tick(60)

pygame.quit()
