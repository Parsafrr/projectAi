class Graph:
    def __init__(self, vertices):
        self.adj = {i: [] for i in range(vertices)}

    def Push(self, s, t):
        self.adj[s].append(t)


class Queue:
    def __init__(self):
        self.queue = []

    def Push(self,index):
        self.queue.append(index)

    
    def Pop(self):
        return self.queue.pop(0)

    def is_empty(self):
        return len(self.queue) == 0

def Bfs(tree):
    queue = Queue()
    queue.Push(0) 
    while not queue.is_empty():
        vertex = queue.Pop()
        print(vertex)
        for i in tree.adj[vertex]:
                queue.Push(i)


# tree = Graph(6) 
# edges = [(0,2), (0,1), (2,3),(2,4),(1,5)]

# for edge in edges:
#     tree.Push(edge[0], edge[1])
# print(tree.adj)
# Bfs(tree)


