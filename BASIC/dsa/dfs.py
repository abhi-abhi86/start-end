"""Complete Depth-First Search (DFS) implementation in Python."""

from collections import defaultdict


class Graph:
    def __init__(self, directed: bool = False):
        self.adj = defaultdict(list)
        self.directed = directed

    def add_edge(self, u, v) -> None:
        self.adj[u].append(v)
        if not self.directed:
            self.adj[v].append(u)
        elif v not in self.adj:
            self.adj[v] = []

    def dfs_recursive(self, start) -> list:
        """DFS traversal starting from a single node (recursive)."""
        visited = set()
        order = []

        def _dfs(node):
            visited.add(node)
            order.append(node)
            for neighbor in self.adj.get(node, []):
                if neighbor not in visited:
                    _dfs(neighbor)

        if start in self.adj:
            _dfs(start)
        return order

    def dfs_iterative(self, start) -> list:
        """DFS traversal starting from a single node (iterative with a stack)."""
        if start not in self.adj:
            return []

        visited = set()
        order = []
        stack = [start]

        while stack:
            node = stack.pop()
            if node in visited:
                continue

            visited.add(node)
            order.append(node)

            # Reverse neighbors so traversal matches recursive order
            for neighbor in reversed(self.adj.get(node, [])):
                if neighbor not in visited:
                    stack.append(neighbor)

        return order

    def dfs_all(self) -> list:
        """DFS across all vertices (handles disconnected graphs)."""
        visited = set()
        order = []

        def _dfs(node):
            visited.add(node)
            order.append(node)
            for neighbor in self.adj.get(node, []):
                if neighbor not in visited:
                    _dfs(neighbor)

        for vertex in list(self.adj.keys()):
            if vertex not in visited:
                _dfs(vertex)

        return order

    def find_path(self, start, target) -> list | None:
        """Find a path from start to target using DFS, or return None if unreachable."""
        visited = set()
        path = []

        def _dfs(node) -> bool:
            visited.add(node)
            path.append(node)

            if node == target:
                return True

            for neighbor in self.adj.get(node, []):
                if neighbor not in visited:
                    if _dfs(neighbor):
                        return True

            path.pop()  # Backtrack
            return False

        if start in self.adj and _dfs(start):
            return path
        return None


if __name__ == "__main__":
    g = Graph(directed=True)
    edges = [
        ("A", "B"),
        ("A", "C"),
        ("B", "D"),
        ("B", "E"),
        ("C", "F"),
        ("E", "F"),
        ("G", "H"),  # Disconnected component
    ]

    for u, v in edges:
        g.add_edge(u, v)

    print("Recursive DFS from A:", g.dfs_recursive("A"))
    print("Iterative DFS from A:", g.dfs_iterative("A"))
    print("Full DFS (all nodes):", g.dfs_all())
    print("Path from A to F:    ", g.find_path("A", "F"))
    print("Path from A to H:    ", g.find_path("A", "H"))
