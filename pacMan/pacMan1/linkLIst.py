import networkx as nx
import matplotlib.pyplot as plt
import numpy as np

class Tree:
    def __init__(self):
        # Adjacency list
        self.adj = {}
        self.lastNodeIndex = 0
        self.node_labels = {}  # For storing matrix states as labels

    def Push(self, state):
        if not state[1]:
            return None
        if self.lastNodeIndex not in self.adj:
            self.adj[self.lastNodeIndex] = []
        self.node_labels[self.lastNodeIndex] = state[0].copy()  # Store the matrix state as a label
        self.adj[self.lastNodeIndex].append(self.lastNodeIndex + 1)
        self.lastNodeIndex += 1


startState = (np.array([[None, 2, 3], [4, 5, 6], [7, 8, 1]]), True)

def successorFunction(state, i, j, I, J):
    state = state.copy()
    tmp = state[i][j]
    state[i][j] = state[I][J]
    state[I][J] = tmp
    return state


def action(state, i, j, direction):
    if not i-1 < 0 and direction == 0 and state[i-1][j] is None:
        state = successorFunction(state, i, j, i-1, j)
        return state, True
    if not j+1 > state.shape[1]-1 and direction == 1 and state[i][j+1] is None:
        state = successorFunction(state, i, j, i, j+1)
        return state, True
    if not i+1 > state.shape[0]-1 and direction == 2 and state[i+1][j] is None:
        state = successorFunction(state, i, j, i+1, j)
        return state, True
    if not j-1 < 0 and direction == 3 and state[i][j-1] is None:
        state = successorFunction(state, i, j, i, j-1)
        return state, True
    else:
        return state, False


def Tree_Search(state, height):
    if height == 3:
        return False
    state = state.copy()
    for i in range(state.shape[0]):
        for j in range(state.shape[1]):
            if state[i][j] is None:
                continue
            for direction in range(4):
                s = action(state, i, j, direction)
                graph.Push(s)
                Tree_Search(s[0], height + 1)


# Function to visualize the tree using NetworkX
def visualize_tree(tree):
    G = nx.DiGraph()

    # Add edges from the adjacency list
    for node, children in tree.adj.items():
        for child in children:
            G.add_edge(node, child)

    # Set labels with the matrix state for each node
    pos = nx.spring_layout(G)
    labels = {node: '\n'.join(str(tree.node_labels[node])) for node in tree.node_labels}

    # Draw the graph
    nx.draw(G, pos, with_labels=False, node_size=2000, node_color="lightblue", font_size=10)
    nx.draw_networkx_labels(G, pos, labels=labels, font_size=8)
    plt.show()


# Initialize tree and start search
graph = Tree()
graph.Push(startState)
Tree_Search(startState[0], 1)

# Visualize the tree
visualize_tree(graph)
