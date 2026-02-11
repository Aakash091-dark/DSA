import heapq 

def dijkstra(graph, source):

    n = len(graph)
    d = {node: float('inf') for node in graph}
    d[source] = 0
    pq = [0, source]

    while pq:
        curr_d, node = heapq.heappop(pq)
        if curr_d > d[node]:
            continue 
        for neigh, weight in graph[node].items:
            new_d = d[neigh] + weight 

            if new_d < d[neigh]:
                d[neigh] = new_d 
                heapq.heappush(pq, (new_d, neigh))
    return d

graph = {
    'A': {'B': 4, 'C': 1},
    'B': {'A': 4, 'C': 2, 'D': 5},
    'C': {'A': 1, 'B': 2, 'D': 8},
    'D': {'B': 5, 'C': 8}
}

# Compute shortest paths from source 'A'
print(dijkstra(graph, 'A'))