import pygame
from time import time
import time
from pacMan import generateState
from pacMan import find_solution
from pacMan import StateSpace


# Main loop
def run(matrices):
    # Initialize Pygame
    pygame.init()

    # Set the dimensions of the window
    width, height = 700, 700
    screen = pygame.display.set_mode((width, height))
    pygame.display.set_caption("Pac-Man Simulation")

    # Define the colors
    WHITE = (255, 255, 255)
    BLACK = (0, 0, 0)
    RED = (255, 0, 0)
    YELLOW = (255, 255, 0)  # Current Pac-Man color
    BLUE = (0, 0, 255)  # Previous Pac-Man positions


    # List to store previous positions of Pac-Man
    previous_positions = []
    def draw_grid(matrix):
        cell_size = min(width // shape[1], height // shape[0])  # Set cell size based on window and grid dimensions
        (X,Y) = (0,0)
        for x in range(shape[0]):
            for y in range(shape[1]):
                value = matrix[x, y]

                # Default color for empty spaces
                color = WHITE  

                # Check if the position was previously Pac-Man's position
                if value == 1:
                    color = YELLOW  # Current Pac-Man
                    (X,Y) = (x,y)
                    previous_positions.append((x, y))  # Save current position
                elif value == 2:
                    color = BLACK  # Walls
                elif value == -1:
                    color = RED  # Food
                elif (x, y) in previous_positions:
                    if (x,y) == (X,Y):
                        continue
                    color = BLUE

                # Draw square cell
                rect = pygame.Rect(y * cell_size, x * cell_size, cell_size, cell_size)
                pygame.draw.rect(screen, color, rect)

                # Draw grid line for visual clarity
                pygame.draw.rect(screen, (200, 200, 200), rect, 1)  # Light gray grid lines for better contrast

    
    running = True
    current_state_index = 0

    pygame.display.flip()
    while running and current_state_index < len(matrices):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        screen.fill(WHITE)
        draw_grid(matrices[current_state_index])
        pygame.display.flip()

        # Update the current state index
        current_state_index += 1

        # Wait for a short duration
        time.sleep(0.005)

    pygame.quit()
    
shape = (20,20)
startState , goalState = generateState(shape)
l = [
    # find_solution( StateSpace.Bfs,startState, goalState,4),
    # find_solution( StateSpace.Dfs,startState, goalState,4),
    # find_solution( StateSpace.Ids,startState, goalState,40),
    find_solution( StateSpace.AStar1,startState, goalState,10),
    find_solution( StateSpace.AStar2,startState, goalState,10)
    
]

# List of state matrices
for i in l:
    stateSpace_matrices = [i.value for i in i[1]]
    run(stateSpace_matrices)
