import pygame
import sys

pygame.init()

# Game window
WIDTH = 500
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Tic-Tac-Toe")

# Colors
WHITE = (255, 255, 255)
BLACK = (30, 30, 30)
BLUE = (50, 120, 220)
RED = (230, 70, 70)
GREEN = (50, 170, 100)

font = pygame.font.Font(None, 60)
small_font = pygame.font.Font(None, 35)

# Game board
board = [""] * 9
player = "X"
game_over = False
winner = ""

def draw_game():
    screen.fill(WHITE)

    title = small_font.render("TIC-TAC-TOE", True, BLACK)
    screen.blit(title, (150, 20))

    # Draw 3 x 3 board
    for i in range(1, 3):
        pygame.draw.line(
            screen, BLACK,
            (50 + i * 133, 100),
            (50 + i * 133, 499), 5
        )
        pygame.draw.line(
            screen, BLACK,
            (50, 100 + i * 133),
            (449, 100 + i * 133), 5
        )

    # Draw X and O
    for i in range(9):
        x = 50 + (i % 3) * 133
        y = 100 + (i // 3) * 133

        if board[i] != "":
            color = BLUE if board[i] == "X" else RED
            text = font.render(board[i], True, color)
            screen.blit(text, text.get_rect(center=(x + 66, y + 66)))

    if game_over:
        if winner == "Draw":
            message = "Match Draw!"
        else:
            message = winner + " Wins!"

        text = small_font.render(message, True, GREEN)
        screen.blit(text, (180, 520))

        restart = small_font.render("Press R to Restart", True, BLACK)
        screen.blit(restart, (125, 560))
    else:
        text = small_font.render("Turn: " + player, True, BLACK)
        screen.blit(text, (200, 530))

def check_winner():
    wins = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6)
    ]

    for a, b, c in wins:
        if board[a] == board[b] == board[c] != "":
            return board[a]

    if "" not in board:
        return "Draw"

    return ""

# Main game loop
while True:
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.MOUSEBUTTONDOWN:
            if not game_over:
                mx, my = event.pos

                if 50 <= mx < 449 and 100 <= my < 499:
                    col = (mx - 50) // 133
                    row = (my - 100) // 133
                    index = row * 3 + col

                    if board[index] == "":
                        board[index] = player
                        result = check_winner()

                        if result:
                            game_over = True
                            winner = result
                        else:
                            player = "O" if player == "X" else "X"

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r:
                board = [""] * 9
                player = "X"
                game_over = False
                winner = ""

    draw_game()
    pygame.display.update()