from pacMan import generateState
from pacMan import find_solution
from pacMan import StateSpace
from time import time
import matplotlib.pyplot as plt

shape = (10,10)
max_depth = (10)
list_of_solution = {"AStar1": [], "AStar2": []}
list_of_numbers_of_node = {"AStar1": [], "AStar2": []}
list_of_numbers_of_runTime = {"AStar1": [], "AStar2": []}
number_of_run = 10
for i in range(number_of_run):
    startState, goalState = generateState(shape)

    s4 = time()
    solution4 = find_solution(
        StateSpace.AStar1, startState, goalState, max_depth)
    e4 = time()

    s5 = time()
    solution5 = find_solution(
        StateSpace.AStar2, startState, goalState, max_depth)
    e5 = time()

    list_of_numbers_of_node["AStar1"].append(len(solution4[1]))
    list_of_numbers_of_node["AStar2"].append(len(solution5[1]))

    list_of_numbers_of_runTime["AStar1"].append(e4 - s4)
    list_of_numbers_of_runTime["AStar2"].append(e5 - s5)

    list_of_solution["AStar1"].append(len(solution4[0]))
    list_of_solution["AStar2"].append(len(solution5[0]))


print(list_of_numbers_of_node)
print(list_of_numbers_of_runTime)
print(list_of_solution)
fig, ax = plt.subplots()
algorithm = ['AStar1', 'AStar2']
counts = [sum(list_of_numbers_of_node['AStar1'])/len(list_of_numbers_of_node['AStar1']),
          sum(list_of_numbers_of_node['AStar2'])/len(list_of_numbers_of_node['AStar2'])]


bar_labels = ['AStar1', 'AStar2']
bar_colors = ['tab:orange', 'tab:red']
ax.bar(algorithm, counts, label=bar_labels, color=bar_colors)
ax.set_ylabel('node complexity')
ax.set_title('')
ax.legend(title='algorithm color')
plt.show()

fig, ax = plt.subplots()
algorithm = ['AStar1', 'AStar2']
counts = [sum(list_of_numbers_of_runTime['AStar1']) / len(list_of_numbers_of_runTime['AStar1']),
          sum(list_of_numbers_of_runTime['AStar2'])/len(list_of_numbers_of_runTime['AStar2'])]

bar_labels = ['AStar1', 'AStar2']
bar_colors = ['tab:orange', 'tab:red']
ax.bar(algorithm, counts, label=bar_labels, color=bar_colors)
ax.set_ylabel('time complexity')
ax.set_title('')
ax.legend(title='algorithm color')
plt.show()
