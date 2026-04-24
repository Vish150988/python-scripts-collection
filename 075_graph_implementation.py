
class Graph:
    \"""A simple graph implementation using an adjacency list.\"""
    def __init__(self):
        self.graph = {}

    def add_edge(self, u, v):
        self.graph.setdefault(u, []).append(v)
        self.graph.setdefault(v, []).append(u) # For undirected graph

    def get_neighbors(self, u):
        return self.graph.get(u, [])

    def __str__(self):
        return str(self.graph)

if __name__ == "__main__":
    g = Graph()
    g.add_edge('A', 'B')
    g.add_edge('B', 'C')
    print(f"Graph: {g}")
    print(f"Neighbors of B: {g.get_neighbors('B')}")
