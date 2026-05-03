import numpy as np


class MDP:
    def __init__(self, startState, noise, discount, reward, goal, trap, block):
        self.states = []
        self.startState = startState
        self.currentState = startState
        self.noise = noise
        self.discount = discount
        self.reward = reward
        self.goal = goal
        self.trap = trap
        self.block = block
        self.value = []
        self.policy = {}
        self.size = np.shape(self.startState)
        self.actions = self.computeActions()

    def computeActions(self):
        actions = {}
        for i in range(self.size[0]):
            for j in range(self.size[1]):
                if (i, j) == self.block:
                    continue
                actions[i, j] = {}
                if i+1 <= self.size[0]-1 and (i+1, j) != self.block:
                    actions[i, j][0] = [i+1, j]
                elif i+1 > self.size[0]-1 and (i+1, j) != self.block:
                    actions[i, j][0] = [i, j]
                if i-1 >= 0 and (i-1, j) != self.block:
                    actions[i, j][1] = [i-1, j]
                elif i-1 < 0 and (i-1, j) != self.block:
                    actions[i, j][1] = [i, j]
                if j+1 <= self.size[1]-1 and (i, j+1) != self.block:
                    actions[i, j][2] = [i, j+1]
                elif j+1 > self.size[1]-1 and (i, j+1) != self.block:
                    actions[i, j][2] = [i, j]
                if j-1 >= 0 and (i, j-1) != self.block:
                    actions[i, j][3] = [i, j-1]
                elif j-1 < 0 and (i, j-1) != self.block:
                    actions[i, j][3] = [i, j]
        return actions

    def createPolicy(self):
        size = np.shape(self.startState)
        for i in range(0, size[0]):
            for j in range(0, size[1]):
                self.policy[(i, j)] = 1

    def computeValue(self):
        self.createPolicy()
        self.currentState[self.goal[0], self.goal[1]] = 1
        self.currentState[self.trap[0], self.trap[1]] = -1
        for _ in range(100):
            newState = np.copy(self.currentState)
            for index in self.actions:
                if index == self.goal or index == self.trap or index == self.block:
                    continue
                vStar = []
                for action in self.actions[index].values():
                    sumValue = 0
                    for act in self.actions[index].values():
                        currentValue = self.currentState[act[0], act[1]]
                        if act == action:
                            p = 1 - self.noise
                        else:
                            p = self.noise / (len(self.actions[index].values()) - 1)
                        sumValue += ((self.reward + (self.discount * currentValue)) * p)
                    vStar.append(sumValue)
                newState[index[0], index[1]] = max(vStar)
            # شرط همگرایی
            # if np.max(np.abs(newState - self.currentState)) < 1e-4:
            #     break
            
            self.currentState = np.copy(newState)
            print(self.currentState)
            

startState = np.zeros((3, 4))

mdp = MDP(startState, 0.2, 0.9, -0.1, (0, 3), (1, 3), (1, 1))

mdp.computeValue()
