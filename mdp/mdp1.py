import numpy as np
import random


class MDP:
    def __init__(self, startState, noise, discount, reward, goal, trap: set, block: set):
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
                if (i, j) in self.block:
                    continue
                actions[i, j] = {}
                if i+1 <= self.size[0]-1 and (i+1, j) not in self.block:
                    actions[i, j][2] = [i+1, j]
                elif i+1 > self.size[0]-1 and (i+1, j) not in self.block:
                    actions[i, j][2] = [i, j]
                if i-1 >= 0 and (i-1, j) not in self.block:
                    actions[i, j][0] = [i-1, j]
                elif i-1 < 0 and (i-1, j) not in self.block:
                    actions[i, j][0] = [i, j]
                if j+1 <= self.size[1]-1 and (i, j+1) not in self.block:
                    actions[i, j][1] = [i, j+1]
                elif j+1 > self.size[1]-1 and (i, j+1) not in self.block:
                    actions[i, j][1] = [i, j]
                if j-1 >= 0 and (i, j-1) not in self.block:
                    actions[i, j][3] = [i, j-1]
                elif j-1 < 0 and (i, j-1) not in self.block:
                    actions[i, j][3] = [i, j]
        return actions

    def createPolicy(self):
        size = np.shape(self.startState)
        for i in range(0, size[0]):
            for j in range(0, size[1]):
                if (i, j) in self.block or (i, j) == self.goal or (i, j) in self.trap:
                    continue
                self.policy[(i, j)] = 0

    def computePolicy(self):
        self.createPolicy()
        for iterPol in range(6):
            self.currentState = self.startState
            self.currentState[self.goal[0], self.goal[1]] = 1

            for x, y in self.trap:
                self.currentState[x, y] = -1

            for iter in range(200):
                newState = np.copy(self.currentState)
                # print(newState)
                for index in self.actions:
                    if index == self.goal or index in self.trap or index in self.block:
                        continue

                    sumValue = 0
                    for policy, action in self.actions[index].items():
                        currentValue = newState[action[0], action[1]]
                        if policy == self.policy[index]:
                            p = 1 - self.noise
                        else:
                            p = self.noise / \
                                (len(self.actions[index].values()) - 1)
                        sumValue += ((self.reward +
                                     (self.discount*currentValue))*p)

                    newState[index[0], index[1]] = sumValue
                if np.max(np.abs(newState - self.currentState)) < 1e-5:
                    break
                self.currentState = np.copy(newState)
                # print(self.currentState)
                # print(self.policy)

            pStar = np.array(list(self.policy.values()))
            # print(self.currentState)
            # print(pStar)
            # print(iter)

            self.computeValue(1)
            if (np.array(list(self.policy.values())) - pStar).any() == 0:
                break

        # print(self.currentState)
        # print(self.policy)
        # print(iterPol)

    def computeValue(self, iter=100):
        self.createPolicy()
        self.currentState[self.goal[0], self.goal[1]] = 1
        for x, y in self.trap:
            self.currentState[x, y] = -1
        for iter in range(iter):
            newState = np.copy(self.currentState)
            # print(newState)
            for index in self.actions:
                if index == self.goal or index in self.trap or index in self.block:
                    continue
                maxValue = -np.inf
                for policy, action in self.actions[index].items():
                    sumValue = 0
                    for pol, act in self.actions[index].items():
                        currentValue = newState[act[0], act[1]]
                        if pol == policy:
                            p = 1 - self.noise
                        else:
                            p = self.noise / \
                                (len(self.actions[index].values()) - 1)
                        sumValue += ((self.reward +
                                     (self.discount*currentValue))*p)

                    if maxValue < sumValue:
                        maxValue = sumValue
                        self.policy[index] = policy

                newState[index[0], index[1]] = maxValue
            if np.max(np.abs(newState - self.currentState)) < 1e-4:
                break
            self.currentState = np.copy(newState)
            # print(self.currentState)
            # print(self.policy)

        # print(self.currentState)
        # print(self.policy)
        # print(iter)

    def agent(self):
        reward = 0
        grid = self.currentState
        action = self.policy
        valid_positions = [
            (i, j) for i in range(np.shape(grid)[0]) for j in range(np.shape(grid)[1])
            if (i, j) not in self.block and (i, j) not in self.trap and (i, j) != self.goal
        ]
        for _ in range(100):
            agentPosition = random.choice(valid_positions) 
            reward += self.runAgent(agentPosition, grid, action, 0)
        return reward / 100

    def runAgent(self, agentPosition, grid, action, reward):
        while True:
            # Get the primary direction (policy decision) for the current position
            if agentPosition not in action:
                break  # If position is invalid (e.g., a terminal state), stop the agent
            
            directions = [action[agentPosition]]  # Primary direction
            for i in range(4):
                if i != action[agentPosition]:
                    directions.append(i)  # Add alternative directions

            # Choose a direction based on noise
            direction = random.choices(directions, weights=(0.8, 0.2, 0.2, 0.2), k=1)[0]

            # Move to the new position
            if direction not in self.actions[agentPosition]:
                break  # If the direction is invalid, terminate the agent's run

            newAgentPosition = self.actions[agentPosition][direction]
            agentReward = grid[newAgentPosition[0], newAgentPosition[1]]

            # If agent reaches a terminal state (goal or trap), stop
            if agentReward in {-1, 1}:
                reward += agentReward
                break

            # Update the agent's position and reward
            agentPosition = tuple(newAgentPosition)
            reward += agentReward

        return reward


startState = np.zeros((4,4), dtype=np.float32)

mdp1 = MDP(startState, 0.2, 0.9, -0.1, (0, 1),
           {(0, 0), (1, 0), (2, 0), (3, 0), (0, 3), (1, 3), (2, 3), (3, 3)}, {(1, 1)})
mdp2 = MDP(startState, 0.2, 0.9, -0.1, (0, 1),
           {(0, 0), (1, 0), (2, 0), (3, 0), (0, 3), (1, 3), (2, 3), (3, 3)}, {(1, 1)})


mdp1.computeValue()
mdp2.computePolicy()
print(mdp1.currentState, mdp1.policy)
print(mdp2.currentState, mdp2.policy)
print(mdp1.agent())
print(mdp2.agent())
