"""
Group D - Problem 1: BFS (Adjacency List) and DFS (Adjacency Matrix)
"""

from collections import deque

class CityGraph:
    def __init__(self, locations):
        self.locations = locations
        self.n = len(locations)
        self.loc_to_idx = {loc: i for i, loc in enumerate(locations)}
        self.adj_matrix = [[0] * self.n for _ in range(self.n)]
        self.adj_list = {loc: [] for loc in locations}

    def add_route(self, u, v):
        i, j = self.loc_to_idx[u], self.loc_to_idx[v]
        self.adj_matrix[i][j] = 1
        self.adj_matrix[j][i] = 1

        self.adj_list[u].append(v)
        self.adj_list[v].append(u)

    def bfs(self, start_node):
        visited = set([start_node])
        queue = deque([start_node])
        traversal = []

        while queue:
            curr = queue.popleft()
            traversal.append(curr)

            for neighbor in self.adj_list[curr]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)
        return traversal

    def dfs(self, start_node):
        start_idx = self.loc_to_idx[start_node]
        visited = [False] * self.n
        traversal = []

        def _dfs_helper(u_idx):
            visited[u_idx] = True
            traversal.append(self.locations[u_idx])

            for v_idx in range(self.n):
                if self.adj_matrix[u_idx][v_idx] == 1 and not visited[v_idx]:
                    _dfs_helper(v_idx)

        _dfs_helper(start_idx)
        return traversal


if __name__ == "__main__":
    locs = ["A", "B", "C", "D", "E"]
    graph = CityGraph(locs)
    graph.add_route("A", "B")
    graph.add_route("A", "C")
    graph.add_route("B", "D")
    graph.add_route("C", "E")

    print("BFS Traversal starting from A:", graph.bfs("A"))
    print("DFS Traversal starting from A:", graph.dfs("A"))