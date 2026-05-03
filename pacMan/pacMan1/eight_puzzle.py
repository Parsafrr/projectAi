import numpy as np


class Tree:
    def __init__(self):
        self.node = {}
        self.adj = {}
        self.lastIndex = 0
        self.currentIndex = 0

    def Push(self, state, parent=None):
        if self.lastIndex not in self.node:
            self.node[self.lastIndex] = []
        if self.lastIndex not in self.adj:
            self.adj[self.lastIndex] = []
        if not parent == None:
            self.adj[parent].append(self.lastIndex)
        self.node[self.lastIndex].append(state)
        self.currentIndex = self.lastIndex
        self.lastIndex += 1





def successorFunction(state, i, j, I, J):
    state = state.copy()
    tmp = state[i][j]
    state[i][j] = state[I][J]
    state[I][J] = tmp
    return state



def action(state, i, j, direction):
    if not i-1 < 0 and direction == 0 and state[i-1][j] == None:
        state = successorFunction(state, i, j, i-1, j)
        return state, True
    if not j+1 > state.shape[1]-1 and direction == 1 and state[i][j+1] == None:
        state = successorFunction(state, i, j, i, j+1)
        return state, True
    if not i+1 > state.shape[0]-1 and direction == 2 and state[i+1][j] == None:
        state = successorFunction(state, i, j, i+1, j)
        return state, True
    if not j-1 < 0 and direction == 3 and state[i][j-1] == None:
        state = successorFunction(state, i, j, i, j-1)
        return state, True
    else:
        return state, False


def findCandidatesForExpansion(state):
    candidates = []
    state = state.copy()
    for i in range(state.shape[0]):
        for j in range(state.shape[1]):
            if state[i][j] == None:
                continue
            for direction in range(5):
                newState = action(state, i, j, direction)
                if not newState[1] == False:
                    candidates.append(newState[0])
    return candidates


def Dfs(tree, candidates, goalState):
    candidates = candidates
    stack = []
    stack.append(0)
    while stack:
        vertex = stack.pop()
        for i in candidates:
            if np.array_equal(i, goalState):
                tree.Push(i, vertex)
                return tree.currentIndex
            tree.Push(i,vertex)
            stack.append(tree.currentIndex)
        candidates = findCandidatesForExpansion(tree.node[stack[-1]][0])





def Bfs(tree, candidates, goalState):
    candidates = candidates
    queue = []
    queue.append(0)
    while not len(queue) == 0:
        vertex = queue.pop(0)
        for i in candidates:
            if np.array_equal(i, goalState):
                tree.Push(i, vertex)
                return tree.currentIndex
            # print(tree.node)
            tree.Push(i, vertex)
            queue.append(tree.currentIndex)

        candidates = findCandidatesForExpansion(tree.node[vertex+1][0])
        # print(candidates)


def Ucs(tree, candidates, goalState):  # uniform cost search
    candidates = candidates
    queue = []
    queue.append(0)
    cost = [0]
    vertex = 0
    while True:
        queue.remove(vertex)
        for i in candidates:
            if np.array_equal(i, goalState):
                tree.Push(i, vertex)
                queue.append(tree.currentIndex)
                return tree.currentIndex
            tree.Push(i, vertex)
            queue.append(tree.currentIndex)
            if tree.currentIndex not in range(len(cost)):
                cost = cost+[1]*(tree.currentIndex - (len(cost)-1))
            cost[tree.currentIndex] += cost[vertex]
        minCost = max(cost)
        for i in queue:
            if cost[i] <= minCost:
                minCost = cost[i]
                minVertex = i
        vertex = minVertex
        candidates = findCandidatesForExpansion(tree.node[minVertex][0])


def Tree_Search1(startState, goalState, strategy):  # strategy is bfs or dfs
    candidates = findCandidatesForExpansion(startState)
    if len(candidates) == 0:
        return "failure"
    vertex = 0
    tree = Tree()
    tree.Push(startState)
    vertex = strategy(tree, candidates, goalState)
    return vertex, tree.adj, tree.node


def path(vertex, adj, node):
    print("<-", node[vertex], end="")
    while vertex != 0:
        for i in adj:
            if vertex in adj[i]:
                vertex = i
        # print("<-",vertex,end="")
        print("<-", node[vertex], end="")


startState = np.array([[None, 2, 3], [1, 5, 6], [4, 7, 8]])
# startState = np.array([[1, 5, 2], [4, None, 3], [7, 8, 6]])
goalState = np.array([[1, 2, 3], [4, 5, 6], [7, 8, None]])

# solution = Tree_Search1(startState, goalState, Bfs)
# path(solution[0],solution[1],solution[2])
# path(solution[0], solution[1], solution[2])
# print(solution[2])
successorFunction1(startState)