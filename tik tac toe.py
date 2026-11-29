
import pygame

pygame.init()

screen = pygame.display.set_mode((600, 800))
pygame.display.set_caption("Tic Tac Toe")

WHITE = (255, 255, 255)
DARK = (18, 18, 18)
BLUE = (50, 120, 255)
GREEN = (30, 180, 90)
GRAY = (180, 180, 180)

font = pygame.font.Font(None, 100)
title_font = pygame.font.Font(None, 60)
small_font = pygame.font.Font(None, 40)
clock = pygame.time.Clock()

# Create the 9 boxes
boxes = []
for row in range(3):
    for col in range(3):
        box = pygame.Rect(
            120 + col * 120,
            220 + row * 120,
            110,
            110
        )
        boxes.append(box)

board = [""] * 9
current_player = "X"
winner = ""
game_over = False

restart_btn = pygame.Rect(180, 650, 240, 65)

winning_lines = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),
    (0, 3, 6), (1, 4, 7), (2, 5, 8),
    (0, 4, 8), (2, 4, 6)
]

def check_winner():
    for a, b, c in winning_lines:
        if board[a] and board[a] == board[b] == board[c]:
            return board[a]

    if "" not in board:
        return "Draw"

    return ""

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            pos = event.pos

            if game_over:
                if restart_btn.collidepoint(pos):
                    board = [""] * 9
                    current_player = "X"
                    winner = ""
                    game_over = False
            else:
                for i, box in enumerate(boxes):
                    if box.collidepoint(pos) and board[i] == "":
                        board[i] = current_player
                        winner = check_winner()

                        if winner:
                            game_over = True
                        else:
                            current_player = (
                                "O" if current_player == "X" else "X"
                            )
                        break

    screen.fill(WHITE)

    title = title_font.render("TIC TAC TOE", True, DARK)
    screen.blit(title, title.get_rect(center=(300, 100)))

    if game_over:
        if winner == "Draw":
            message = "It's a Draw!"
        else:
            message = winner + " Wins!"

        color = BLUE if winner == "X" else GREEN
    else:
        message = "Player " + current_player + "'s Turn"
        color = DARK

    message_text = small_font.render(message, True, color)
    screen.blit(message_text, message_text.get_rect(center=(300, 165)))

    for i, box in enumerate(boxes):
        pygame.draw.rect(screen, DARK, box, border_radius=8)

        if board[i] != "":
            mark = font.render(
                board[i],
                True,
                BLUE if board[i] == "X" else GREEN
            )
            screen.blit(mark, mark.get_rect(center=box.center))

    if game_over:
        pygame.draw.rect(
            screen, GRAY, restart_btn, border_radius=12
        )
        restart_text = small_font.render("Play Again", True, DARK)
        screen.blit(
            restart_text,
            restart_text.get_rect(center=restart_btn.center)
        )

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
