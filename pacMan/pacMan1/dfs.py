class Graph:
    def __init__(self, vertices):
        # Adjacency list
        self.size = len(vertices)
        self.adj = {i: [] for i in vertices}

    def Push(self, s, t):
        self.adj[s].append(t)


class Stack:
    def __init__(self):
        self.stack = []
        self.top = 0

    def Push(self, vertex):
        self.stack.append(vertex)

    def Pop(self):
        vertex = self.stack.pop()
        return vertex
    
    def is_empty(self):
        return len(self.stack) == 0


def Dfs(tree):
    stack = Stack()
    stack.Push(0)
    while not stack.is_empty():
        vertex = stack.Pop()
        for i in tree.adj[vertex]:
            stack.Push(i)
    return path




vertices = [0, 1, 2, 3, 4]
graph = Graph(vertices)
edges = [(0, 2), (0, 1), (2, 3), (2, 4)]

for edge in edges:
    graph.Push(edge[0], edge[1])
