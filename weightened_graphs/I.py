import heapq

def dijkstra(graph, start):
    dist = {node: float('inf') for node in graph}
    dist[start] = 0
    pq = [(0, start)]
    heapq.heapify(pq)
    
    while pq:
        cur_dist, cur_v = heapq.heappop(pq)
        
        if dist[cur_v] < cur_dist:
            continue
        
        for n, w in graph[cur_v].items():
            d = cur_dist + w
            if d < dist[n]:
                dist[n] = d
                heapq.heappush(pq, (d, n))
    
    return max(dist.values())

N, M = map(int, input().split())
graph = {i: {} for i in range(1, N+1)}
for _ in range(M):
    u, v, l = map(int, input().split())
    graph[u][v] = l
    graph[v][u] = l

min_d = float('inf')
min_p = 1
for i in range(1, N+1):
    max_d = dijkstra(graph, i)
    if max_d < min_d:
        min_p = i
        min_d = max_d

print(min_p)