def has_cycle_undirected(graph):
    visited = set()

    def dfs(node,parent):
        visited.add(node)
        return any(neigh in visited and neigh != parent or dfs(neigh,node) for neigh in graph.get(node, []))
    return any(dfs(node, -1) for node in graph if node not in visited)
graph = {0: [1, 2], 1: [0, 2], 2: [0, 1]}  # Cycle exists
print(has_cycle_undirected(graph))