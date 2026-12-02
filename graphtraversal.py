
class Graph:
    def __init__(self, V):
        self.__V = V
        self.__adj = [[] for _ in range(V)]

    def addEdge(self, u, v):
        self.__adj[u].append(v)
        self.__adj[v].append(u)

    def neighbors(self, u):
        return self.__adj[u]

    def dfsHelper(self, u, visited):
        visited[u] = True
        print(u, end=" ")

        for v in self.neighbors(u):
            if not visited[v]:
                self.dfsHelper(v, visited)

    def dfsFrom(self, start):
        visited = [False] * self.__V
        self.dfsHelper(start, visited)
        print()

    def iterativeDFS(self, start):
        visited = [False] * self.__V
        stack = [start]

        while stack:
            u = stack.pop()

            if visited[u]:
                continue

            visited[u] = True
            print(u, end=" ")

            for v in reversed(self.neighbors(u)):
                if not visited[v]:
                    stack.append(v)

        print()

    def bfs(self, start):
        visited = [False] * self.__V
        distance = [-1] * self.__V
        parent = [-1] * self.__V

        queue = []

        visited[start] = True
        distance[start] = 0
        queue.append(start)

        while queue:
            u = queue.pop(0)
            print(u, end=" ")

            for v in self.neighbors(u):
                if not visited[v]:
                    visited[v] = True
                    distance[v] = distance[u] + 1
                    parent[v] = u
                    queue.append(v)

        print()
        print("Distance:", distance)
        print("Parent:", parent)


# Main Program
g = Graph(6)

# Replace these edges with the edges from Part 1
edges = [
    # (0, 1),
    # (0, 2),
]

for u, v in edges:
    g.addEdge(u, v)

print("Adjacency List:")
for i in range(6):
    print(i, ":", g.neighbors(i))

print("\nRecursive DFS:")
g.dfsFrom(0)

print("\nIterative DFS:")
g.iterativeDFS(0)

print("\nBFS:")
g.bfs(0)
