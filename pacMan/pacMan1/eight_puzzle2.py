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
        blank = ()
        action = [(-1, 0), (0, 1), (1, 0), (0, -1)]
        candidates = []
        for i in range(len(state)):
            for j in range(len(state[i])):
                if state[i][j] == None:
                    I, J = (i, j)
        for i in action:
            if 0 <= I+i[0] <= 2 and 0 <= J+i[1] <= 2:
                state = self.value.copy()
                tmp = state[I+i[0]][J+i[1]]
                state[I+i[0]][J+i[1]] = None
                state[I][J] = tmp
                s = State(self, state, self.depth+1, self.cost)
                candidates.append(s)
        return candidates


class StateSpace:
    def __init__(self, startSpace, goalState):
        self.list = []
        self.startState = State(None, startState, 0, 0)
        self.goalState = goalState
        self.list.append(self.startState)

    def Push(self, node):
        self.list.append(node)

    def Dfs(self):
        stack = []
        stack.append(self.startState)
        while len(stack) != 0:
            node = stack.pop()
            candidates = node.successorFunction()
            for i in candidates:
                if np.array_equal(i.value, self.goalState):
                    self.Push(i)
                    return i
                else:
                    self.Push(i)
                    stack.append(i)

    def estimate(self,state):
        Sum = 0 
        for i in range(len(state)):
            for j in range(len(state[i])):
                previousPosition = np.where(state == state[i][j])
                currentPosition = np.where(self.goalState == state[i][j])
                # print(previousPosition,currentPosition)
                Sum += math.sqrt(pow((previousPosition[0]-currentPosition[0]),2)+pow((previousPosition[1]-currentPosition[1]),2))
        return Sum

    def heuristic(self):
        candidate = self.startState
        while True:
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
        candidate = self.startState
        while True:
            candidates = candidate.successorFunction()
            candidate = None
            estimates = []
            Costs = []
            for i in candidates:
                if np.array_equal(i.value, self.goalState):
                    self.Push(i)
                    return i
                estimates.append(self.estimate(i.value)) 

            Costs = [i.cost for i in candidates]
            sumOfEstimatesAndCosts = [Costs[i]+estimates[i] for i in range(len(Costs))]
            candidate = candidates[sumOfEstimatesAndCosts.index(min(sumOfEstimatesAndCosts))] 
            self.Push(candidate)

    def Bfs(self):
        queue = []
        queue.append(self.startState)
        while not len(queue) == 0:
            node = queue.pop(0)
            candidates = node.successorFunction()
            for i in candidates:
                if np.array_equal(i.value, self.goalState):
                    self.Push(i)
                    return i
                self.Push(i)
                queue.append(i)

    def Ucs(self):  # uniform cost search
        queue = []
        queue.append(self.startState)
        cost = {}
        while True:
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

    def Ids(self):
        stack = []
        limit = 1
        while True:
            self.list = []
            stack = []
            stack.append(self.startState)
            while stack:
                node = stack.pop()
                if node.depth >limit:
                    continue
                candidates = node.successorFunction()
                for i in candidates:
                    if np.array_equal(i.value, self.goalState):
                        self.Push(i)
                        return i
                    else:
                        self.Push(i)
                        stack.append(i)
            limit += 1

            


# startState = np.array([[1, 2, 3], [4, 5, 6], [7, 8, None]])
# startState = np.array([[1, 2, 3], [None, 5, 6], [4, 7, 8]])
startState = np.array([[1, 5, 2], [4, 8, 3], [None, 7, 6]])
goalState = np.array([[1, 2, 3], [4, 5, 6], [7, 8, None]])

stateSpace = StateSpace(startState, goalState)


answer = stateSpace.AStar()
print(answer.value, end="->")
while answer.parent != None:
    print(answer.parent.value, end="->")
    answer = answer.parent
print(len(stateSpace.list))
