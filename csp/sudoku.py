import pygame
import sys

# Initialize pygame
pygame.init()

# Constants
WIDTH, HEIGHT = 540, 540  # Window size
GRID_SIZE = 9             # Sudoku grid size (9x9)
CELL_SIZE = WIDTH // GRID_SIZE  # Size of each cell
LINE_COLOR = (0, 0, 0)    # Black lines
BG_COLOR = (255, 255, 255)  # White background
HIGHLIGHT_COLOR = (173, 216, 230)  # Light blue highlight
FONT_COLOR = (0, 0, 0)    # Black text
FONT = pygame.font.Font(None, 36)

# Create the display
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Sudoku")

# Initialize the Sudoku board with 0s (empty cells)
board = [[0 for _ in range(GRID_SIZE)] for _ in range(GRID_SIZE)]

# Draw the grid
def draw_grid():
    for i in range(GRID_SIZE + 1):
        line_width = 3 if i % 3 == 0 else 1
        # Vertical lines
        pygame.draw.line(screen, LINE_COLOR, (i * CELL_SIZE, 0), (i * CELL_SIZE, HEIGHT), line_width)
        # Horizontal lines
        pygame.draw.line(screen, LINE_COLOR, (0, i * CELL_SIZE), (WIDTH, i * CELL_SIZE), line_width)

# Draw numbers on the grid
def draw_numbers():
    for row in range(GRID_SIZE):
        for col in range(GRID_SIZE):
            if board[row][col] != 0:
                text = FONT.render(str(board[row][col]), True, FONT_COLOR)
                screen.blit(text, (col * CELL_SIZE + CELL_SIZE // 3, row * CELL_SIZE + CELL_SIZE // 4))

# Highlight the selected cell
def highlight_cell(row, col):
    pygame.draw.rect(screen, HIGHLIGHT_COLOR, (col * CELL_SIZE, row * CELL_SIZE, CELL_SIZE, CELL_SIZE))

# Main game loop
selected_cell = None
running = True
while running:
    screen.fill(BG_COLOR)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN:
            x, y = pygame.mouse.get_pos()
            selected_cell = (y // CELL_SIZE, x // CELL_SIZE)
        elif event.type == pygame.KEYDOWN:
            if selected_cell and event.unicode.isdigit():
                row, col = selected_cell
                num = int(event.unicode)
                board[row][col] = num if 1 <= num <= 9 else 0

    # Draw elements
    if selected_cell:
        highlight_cell(*selected_cell)
    draw_grid()
    draw_numbers()

    pygame.display.flip()

pygame.quit()
sys.exit()
