# state = [[1, 2, 3],
#          [4, 5, None],
#          [7, 8, 6],]
state = [[1, 2, 3],
         [None, 7, 6],
         [4,5,8],]
statePosition = {}
for i in range(len(state)):
    for j in range(len(state[i])):
        statePosition[state[i][j]] = (i, j)

goalState = [[1, 2, 3],
             [4, 5, 6],
             [7, 8, None],]
goalStatePosition = {}
for i in range(len(goalState)):
    for j in range(len(goalState[i])):
        goalStatePosition[goalState[i][j]] = (i, j)


def mis(state, goalState):
    n_mis = 0
    for i in range(len(state)):
        for j in range(len(state[i])):
            if state[i][j] != goalState[i][j]:
                n_mis += 1
    return n_mis


def euc(statePosition, goalStatePosition):
    s = 0
    for i in state:
        for j in i:

            s += ((statePosition[j][0]-goalStatePosition[j][0]) **
                    2 + (statePosition[j][1]-goalStatePosition[j][1])**2)**0.5
    return s

def man(statePosition, goalStatePosition):
    s = 0
    for i in state:
        for j in i:

            s += (abs(statePosition[j][0]-goalStatePosition[j][0]) 
                     + abs(statePosition[j][1]-goalStatePosition[j][1]))
    return s

print(mis(state, goalState))
print(euc(statePosition,goalStatePosition))
print(man(statePosition,goalStatePosition))

