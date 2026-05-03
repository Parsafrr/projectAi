from random import randint
import numpy as np
import math


class State:
    def __init__(self, parent, value, depth, cost):
        self.parent = parent
        self.value = value
        self.depth = depth
        self.cost = cost+1


    def successorFunction(self):
        state = self.value
        action = [(-1, 0), (0, 1), (1, 0), (0, -1)]
        candidates = []
        for i in range(len(state)):
            for j in range(len(state[i])):
                if state[i][j] == 1:
                    I, J = (i, j)
        shape = np.shape(self.value)
        for i in action:
            if 0 <= I+i[0] < shape[0] and 0 <= J+i[1] < shape[1] and not (state[I+i[0], J+i[1]] == 2):
                state = self.value.copy()
                tmp = state[I][J]
                state[I+i[0]][J+i[1]] += tmp
                state[I][J] -= tmp
                s = State(self, state, self.depth+1, self.cost)
                candidates.append(s)
        return candidates


class StateSpace:
    def __init__(self, startState, goalState):
        self.list = []
        self.startState = State(None, startState, 0, 0)
        self.goalState = goalState
        self.list.append(self.startState)
        self.max_depth = 10000

    def Push(self, node):
        self.list.append(node)

    def Dfs(self):
        if np.array_equal(self.startState, self.goalState):
            return None
        stack = []
        stack.append(self.startState)
        while stack:
            self.Push(stack[-1])
            node = stack.pop()
            candidates = node.successorFunction()
            for i in candidates:
                if np.array_equal(i.value, self.goalState):
                    # self.Push(i)
                    return i
                else:
                    # self.Push(i)
                    stack.append(i)
            # print(len(stack))
            # print(node.depth)
            if node.depth > self.max_depth:
                break

    def estimate(self, state):
        distance = 0
        PacManPosition = np.where(state == 1)
        FoodPosition = np.where(state == -1)
        # print(PacManPosition[0])
        distance += math.sqrt(pow((PacManPosition[0]-FoodPosition[0]), 2)+pow(
            (PacManPosition[1]-FoodPosition[1]), 2))
        return distance

    def heuristic(self):
        if np.array_equal(self.startState, self.goalState):
            return None
        candidate = self.startState
        candidates = []
        while candidates:
            candidates = candidate.successorFunction()
            candidate = None
            estimates = []
            for i in candidates:
                if np.array_equal(i.value, self.goalState):
                    self.Push(i)
                    return i
                estimates.append(self.estimate(i.value))
            estimates.index(min(estimates))
            candidate = candidates[estimates.index(min(estimates))]
            self.Push(candidate)

    def AStar(self):
        if np.array_equal(self.startState, self.goalState):
            return None
        candidate = self.startState
        candidates = []
        while True:
            candidates = candidate.successorFunction()
            if len(candidates) == 0:
                break
            candidate = None
            estimates = []
            Costs = []
            for i in candidates:
                if np.array_equal(i.value, self.goalState):
                    self.Push(i)
                    return i
                estimates.append(self.estimate(i.value))

            Costs = [i.cost for i in candidates]
            sumOfEstimatesAndCosts = [Costs[i]+estimates[i]
                                      for i in range(len(Costs))]
            candidate = candidates[sumOfEstimatesAndCosts.index(
                min(sumOfEstimatesAndCosts))]
            self.Push(candidate)
            # print(len(candidates))
            if candidate.depth > self.max_depth:
                break

    def Bfs(self):
        if np.array_equal(self.startState, self.goalState):
            return None
        queue = []
        queue.append(self.startState)
        while queue:
            node = queue.pop(0)
            candidates = node.successorFunction()
            for i in candidates:
                if np.array_equal(i.value, self.goalState):
                    self.Push(i)
                    return i
                self.Push(i)
                queue.append(i)
            # print(len(queue))
            if len(self.list) > self.max_depth:
                break

    def Ucs(self):  # uniform cost search
        if np.array_equal(self.startState, self.goalState):
            return None
        queue = []
        queue.append(self.startState)
        cost = {}
        while queue:
            cost = {queue[j].cost: queue[j] for j in range(len(queue))}
            minNodeCost = cost[min(cost.keys())]
            queue.remove(minNodeCost)
            candidates = minNodeCost.successorFunction()
            for i in candidates:
                if np.array_equal(i.value, goalState):
                    self.Push(i)
                    return i
                else:
                    self.Push(i)
                    queue.append(i)
            # print(len(queue))

    def Ids(self):
        if np.array_equal(self.startState, self.goalState):
            return None
        stack = []
        limit = 1
        while True:
            self.list = []
            stack = []
            stack.append(self.startState)
            while stack:
                node = stack.pop()
                if node.depth > limit:
                    continue
                candidates = node.successorFunction()
                if len(candidates) == 0:
                    return
                for i in candidates:
                    if np.array_equal(i.value, self.goalState):
                        self.Push(i)
                        return i
                    else:
                        self.Push(i)
                        stack.append(i)
            limit += 1
            # print(node.depth)
            if node.depth > self.max_depth:
                break


def generateGame(shape, strategy):
    startState = np.zeros((shape[0], shape[1]), int)
    goalState = np.zeros((shape[0], shape[1]), int)
    x0 = randint(0, shape[0]-1)
    y0 = randint(0, shape[0]-1)
    x1 = randint(0, shape[1]-1)
    y1 = randint(0, shape[1]-1)
    while (x0, y0) == (x1, y1):
        x1 = randint(0, shape[1]-1)
        y1 = randint(0, shape[1]-1)
    for i in range(0, shape[0]*shape[1]):
        num = randint(0, 10)
        if num == 0:
            I, J = randint(0, shape[0]-1), randint(0, shape[1]-1)
            if (I, J) == (x0, y0) or (I, J) == (x1, y1):
                continue
            startState[I, J] = 2
            goalState[I, J] = 2
        else:
            continue
    startState[x0, y0] = 1
    startState[x1, y1] = -1
    stateSpace = StateSpace(startState, goalState)
    answer = strategy(stateSpace)
    if answer == None:
        return [], stateSpace.list
    solution = []
    solution.append(answer.value)
    while answer.parent != None:
        solution.append(answer.parent.value)
        answer = answer.parent
    solution.reverse()
    return solution, stateSpace.list


# def generateGame2(shape, strategy):
#     startState = np.zeros((shape[0], shape[1]), int)
#     goalState = np.zeros((shape[0], shape[1]), int)
#     x0 = 0
#     y0 = 0
#     x1 = 5
#     y1 = 5
#     startState[x0, y0] = 1
#     startState[x1, y1] = -1
#     stateSpace = StateSpace(startState, goalState)
#     answer = strategy(stateSpace)
#     solution = []
#     solution.append(answer.value)
#     while answer.parent != None:
#         solution.append(answer.parent.value)
#         answer = answer.parent
#     solution.reverse()
#     return solution, stateSpace.list


# s2 = generateGame2((10, 10), StateSpace.Ids)
# s1 = generateGame2((10, 10), StateSpace.Bfs)
# print(len(s1[0]) == len(s2[0]))
