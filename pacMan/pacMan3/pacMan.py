from random import randint
import numpy as np
import math


class State:
    def __init__(self, parent, value, depth, cost, PacManPosition, FoodPosition):
        self.parent = parent
        self.value = value
        self.depth = depth
        self.cost = cost+1
        self.PacManPosition = PacManPosition
        self.FoodPosition = FoodPosition

    def successorFunction(self):
        state = self.value
        action = [(-1, 0), (0, 1), (1, 0), (0, -1)]
        candidates = []
        I, J = self.PacManPosition
        shape = np.shape(self.value)
        for i in action:
            newPosition = (I+i[0], J+i[1])
            if 0 <= newPosition[0] < shape[0] and 0 <= newPosition[1] < shape[1] and not (state[I+i[0], J+i[1]] == 2):
                state = self.value.copy()
                tmp = state[I, J]
                state[I+i[0], J+i[1]] += tmp
                state[I, J] -= tmp
                s = State(self, state, self.depth+1, self.cost,
                          newPosition, self.FoodPosition)
                candidates.append(s)
        return candidates


class StateSpace:
    def __init__(self, startState, goalState, max_depth):
        self.list = []
        self.startState = State(None, startState, 0, 0, np.where(
            startState == 1), np.where(startState == -1))
        self.goalState = goalState
        self.list.append(self.startState)
        self.max_depth = max_depth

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

    def estimate1(self, state):
        distance = 0
        PacManPosition = np.where(state == 1)
        FoodPosition = np.where(state == -1)
        distance += math.sqrt(pow((PacManPosition[0]-FoodPosition[0]), 2)+pow(
            (PacManPosition[1]-FoodPosition[1]), 2))
        return distance

    def estimate2(self, state):
        distance = 0
        PacManPosition = np.where(state == 1)
        FoodPosition = np.where(state == -1)
        distance += abs(PacManPosition[0]-FoodPosition[0]) + \
            abs(PacManPosition[1]-FoodPosition[1])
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

    def AStar(self, estimate):
        # count = 0
        if np.array_equal(self.startState, self.goalState):
            return None
        candidate = self.startState
        candidates = []
        while True:
            candidates.extend(candidate.successorFunction())
            # candidates = candidate.successorFunction()
            if len(candidates) == 0:
                break
            candidate = None
            estimates = []
            Costs = []
            for i in candidates:
                if np.array_equal(i.value, self.goalState):
                    self.Push(i)
                    return i
                estimates.append(estimate(i.value))

            Costs = [i.depth for i in candidates]
            sumOfEstimatesAndCosts = [Costs[i]+estimates[i]
                                      for i in range(len(Costs))]
            candidate = candidates.pop(sumOfEstimatesAndCosts.index(
                min(sumOfEstimatesAndCosts)))
            print(candidate.depth)
            self.Push(candidate)
            # print(len(candidates))
            if candidate.depth > self.max_depth:
                break
            # count+=1
            # if count > self.max_depth:
            #     break

    def AStar1(self):
        return self.AStar(self.estimate1)

    def AStar2(self):
        return self.AStar(self.estimate2)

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
            if node.depth > self.max_depth:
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
                if np.array_equal(i.value, self.goalState):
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
        limit = 0
        while True:
            self.list = []
            stack = []
            stack.append(self.startState)
            while stack:
                node = stack.pop()
                self.Push(node)
                if node.depth > limit:
                    continue
                candidates = node.successorFunction()
                if len(candidates) == 0:
                    return
                for i in candidates:
                    if np.array_equal(i.value, self.goalState):
                        self.Push(i)
                        return i
                    stack.append(i)
            print(node.depth,len(self.list))
            limit += 1
            if node.depth > self.max_depth:
                break


def generateState(shape):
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
        num = randint(0, 2)
        # num = randint(0, 3)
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

    return startState, goalState


def find_solution(strategy, startState, goalState, max_depth):
    stateSpace = StateSpace(startState, goalState, max_depth)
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
