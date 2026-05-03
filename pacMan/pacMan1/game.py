from pacMan import generateGame
from pacMan import StateSpace
import pygame
import numpy as np
from time import time
import matplotlib.pyplot as plt

shape = (10, 10)
list_of_numbers_of_node = {"Bfs": [], "Dfs": [], "Ids": [], "AStar": []}
list_of_numbers_of_runTime = {"Bfs": [], "Dfs": [], "Ids": [], "AStar": []}
number_of_run = 10
for i in range(number_of_run):
    s1 = time()
    solution1 = generateGame(shape, StateSpace.Bfs)
    e1 = time()

    s2 = time()
    solution2 = generateGame(shape, StateSpace.Dfs)
    e2 = time()

    s3 = time()
    solution3 = generateGame(shape, StateSpace.Ids)
    e3 = time()

    s4 = time()
    solution4 = generateGame(shape, StateSpace.AStar)
    e4 = time()

    list_of_numbers_of_node["Bfs"].append(len(solution1[1]))
    list_of_numbers_of_node["Dfs"].append(len(solution2[1]))
    list_of_numbers_of_node["Ids"].append(len(solution3[1]))
    list_of_numbers_of_node["AStar"].append(len(solution4[1]))

    list_of_numbers_of_runTime["Bfs"].append(e1 - s1)
    list_of_numbers_of_runTime["Dfs"].append(e2 - s2)
    list_of_numbers_of_runTime["Ids"].append(e3 - s3)
    list_of_numbers_of_runTime["AStar"].append(e4 - s4)


print(list_of_numbers_of_node)
print(list_of_numbers_of_runTime)
fig, ax = plt.subplots()
algorithm = ['Bfs', 'Dfs', 'Ids', 'AStar']
counts = [sum(list_of_numbers_of_node['Bfs'])/len(list_of_numbers_of_node['Bfs']),
          sum(list_of_numbers_of_node['Dfs'])/len(list_of_numbers_of_node['Dfs']),
          sum(list_of_numbers_of_node['Ids'])/len(list_of_numbers_of_node['Ids']),
          sum(list_of_numbers_of_node['AStar'])/len(list_of_numbers_of_node['AStar'])]

bar_labels = ['Bfs', 'Dfs', 'Ids', 'AStar']
bar_colors = ['tab:purple', 'tab:blue', 'tab:green', 'tab:orange']
ax.bar(algorithm, counts, label=bar_labels, color=bar_colors)
ax.set_ylabel('node complexity')
ax.set_title('')
ax.legend(title='algorithm color')
plt.show()

fig, ax = plt.subplots()
algorithm = ['Bfs', 'Dfs', 'Ids', 'AStar']
counts = [sum(list_of_numbers_of_runTime['Bfs'])/len(list_of_numbers_of_runTime['Bfs']),
          sum(list_of_numbers_of_runTime['Dfs'])/len(list_of_numbers_of_runTime['Dfs']),
          sum(list_of_numbers_of_runTime['Ids'])/len(list_of_numbers_of_runTime['Ids']),
          sum(list_of_numbers_of_runTime['AStar'])/len(list_of_numbers_of_runTime['AStar'])]

bar_labels = ['Bfs', 'Dfs', 'Ids', 'AStar']
bar_colors = ['tab:purple', 'tab:blue', 'tab:green', 'tab:orange']
ax.bar(algorithm, counts, label=bar_labels, color=bar_colors)
ax.set_ylabel('time complexity')
ax.set_title('')
ax.legend(title='algorithm color')
plt.show()

# Initialize Pygame
# pygame.init()

# Set the dimensions of the window
# width, height = 700,700
# screen = pygame.display.set_mode((width, height))
# pygame.display.set_caption("")

# Define the colors
# WHITE = (255, 255, 255)
# BLACK = (0, 0, 0)
# RED = (255, 0, 0)
# YELLOW = (255, 255, 0)
# BLUE = (0,0,255)

# List of state matrices
# matrices = [i.value for i in solution[1]]
# state_matrices = solution[0]
# last_positions = []
# def draw_grid(matrix):
#     cell_size = 30
#     # print(cell_size)
#     # cell_size = 15
#     for x in range(shape[0]):
#         for y in range(shape[1]):
#             value = matrix[x, y]
#             color = WHITE  # Default color if the value is not 1, 2, or -1
#             if value == 1:
#                 last_positions.append((x,y))
#                 color = YELLOW
#             elif value == 2:
#                 color = BLACK
#             elif value == -1:
#                 color = RED
#             for i in last_positions:
#                 center = (i[1] * cell_size + cell_size // 2, i[0] * cell_size + cell_size // 2)
#                 pygame.draw.circle(screen, BLUE, center, cell_size // 2)
#             center = (y * cell_size + cell_size // 2, x * cell_size + cell_size // 2)
#             pygame.draw.circle(screen, color, center, cell_size // 2)

# Main loop
# def run(state_matrices):
#     running = True
#     current_state_index = 0

#     pygame.display.flip()
#     while running and current_state_index < len(state_matrices):
#         for event in pygame.event.get():
#             if event.type == pygame.QUIT:
#                 running = False
#         screen.fill(WHITE)

#         draw_grid(state_matrices[current_state_index])
#         pygame.display.flip()

#         # Update the current state index
#         current_state_index = (current_state_index + 1)

#         # Wait for half a second
#         time.sleep(0.1)

#     pygame.quit()
# run(matrices)
