from pacMan import generateState
from pacMan import find_solution
from pacMan import StateSpace
from time import time   
import matplotlib.pyplot as plt

shape = (5,5)
max_depth = (25)
list_of_solution = {"Bfs": [], "Dfs": [], "Ids": [], "AStar1": [], "AStar2": []}
list_of_numbers_of_node = {"Bfs": [], "Dfs": [], "Ids": [], "AStar1": [], "AStar2": []}
list_of_numbers_of_runTime = {"Bfs": [], "Dfs": [], "Ids": [], "AStar1": [], "AStar2": []}
number_of_run = 3
for i in range(number_of_run):
    startState , goalState = generateState(shape)
    
    s1 = time()
    solution1 = find_solution(StateSpace.Bfs,startState,goalState,max_depth)
    e1 = time()

    s2 = time()
    solution2 = find_solution(StateSpace.Dfs,startState,goalState,max_depth)
    e2 = time()

    s3 = time()
    solution3 = find_solution(StateSpace.Ids,startState,goalState,max_depth)
    e3 = time()

    s4 = time()
    solution4 = find_solution(StateSpace.AStar1,startState,goalState,max_depth)
    e4 = time()
    
    s5 = time()
    solution5 = find_solution(StateSpace.AStar2,startState,goalState,max_depth)
    e5 = time()

    list_of_numbers_of_node["Bfs"].append(len(solution1[1]))
    list_of_numbers_of_node["Dfs"].append(len(solution2[1]))
    list_of_numbers_of_node["Ids"].append(len(solution3[1]))
    list_of_numbers_of_node["AStar1"].append(len(solution4[1]))
    list_of_numbers_of_node["AStar2"].append(len(solution5[1]))

    list_of_numbers_of_runTime["Bfs"].append(e1 - s1)
    list_of_numbers_of_runTime["Dfs"].append(e2 - s2)
    list_of_numbers_of_runTime["Ids"].append(e3 - s3)
    list_of_numbers_of_runTime["AStar1"].append(e4 - s4)
    list_of_numbers_of_runTime["AStar2"].append(e5 - s5)
    
    list_of_solution["Bfs"].append(len(solution1[0]))
    list_of_solution["Dfs"].append(len(solution2[0]))
    list_of_solution["Ids"].append(len(solution3[0]))
    list_of_solution["AStar1"].append(len(solution4[0]))
    list_of_solution["AStar2"].append(len(solution5[0]))


print(list_of_numbers_of_node)
print(list_of_numbers_of_runTime)
print(list_of_solution)
fig, ax = plt.subplots()
algorithm = ['Bfs', 'Dfs', 'Ids', 'AStar1','AStar2']
counts = [sum(list_of_numbers_of_node['Bfs'])/len(list_of_numbers_of_node['Bfs']),
          sum(list_of_numbers_of_node['Dfs'])/len(list_of_numbers_of_node['Dfs']),
          sum(list_of_numbers_of_node['Ids'])/len(list_of_numbers_of_node['Ids']),
          sum(list_of_numbers_of_node['AStar1'])/len(list_of_numbers_of_node['AStar1']),
          sum(list_of_numbers_of_node['AStar2'])/len(list_of_numbers_of_node['AStar2'])]


bar_labels = ['Bfs', 'Dfs', 'Ids', 'AStar1', 'AStar2']
bar_colors = ['tab:purple', 'tab:blue', 'tab:green', 'tab:orange', 'tab:red']
ax.bar(algorithm, counts, label=bar_labels, color=bar_colors)
ax.set_ylabel('node complexity')
ax.set_title('')
ax.legend(title='algorithm color')
plt.show()

fig, ax = plt.subplots()
algorithm = ['Bfs', 'Dfs', 'Ids', 'AStar1','AStar2']
counts = [sum(list_of_numbers_of_runTime['Bfs'])/len(list_of_numbers_of_runTime['Bfs']),
          sum(list_of_numbers_of_runTime['Dfs'])/len(list_of_numbers_of_runTime['Dfs']),
          sum(list_of_numbers_of_runTime['Ids'])/len(list_of_numbers_of_runTime['Ids']),
          sum(list_of_numbers_of_runTime['AStar1'])/len(list_of_numbers_of_runTime['AStar1']),
          sum(list_of_numbers_of_runTime['AStar2'])/len(list_of_numbers_of_runTime['AStar2'])]

bar_labels = ['Bfs', 'Dfs', 'Ids', 'AStar1', 'AStar2']
bar_colors = ['tab:purple', 'tab:blue', 'tab:green', 'tab:orange', 'tab:red']
ax.bar(algorithm, counts, label=bar_labels, color=bar_colors)
ax.set_ylabel('time complexity')
ax.set_title('')
ax.legend(title='algorithm color')
plt.show()
