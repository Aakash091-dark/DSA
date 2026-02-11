def has_cycle_directed(graph):
    visited, stack = set(), set()

    def dfs(node):
        if node in stack : return True
        if node in visited: return False
        visited.add(node); stack.add(node)
        if any(dfs(neigh) for neigh in graph.get(node,[])): return True
        stack.remove(node)
        return False
    return any(dfs(node) for node in graph)
graph = {0: [1], 1: [2], 2: [0]}  # Cycle exists
print(has_cycle_directed(graph)) 