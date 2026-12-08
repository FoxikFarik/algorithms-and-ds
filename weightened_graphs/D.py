import heapq

N = int(input())
costs = [0] + list(map(int, input().split()))
graph = {i: {} for i in range(N+1)}
M = int(input())
for _ in range(M):
    u, v = map(int, input().split())
    graph[u][v] = costs[u]
    graph[v][u] = costs[v]
    
dist = {i: float('inf') for i in range(1, N+1)}
s = 1
f = N
pq = []
dist[s] = 0
heapq.heappush(pq, (0, s))
while pq:
    cur_dist, cur_node = heapq.heappop(pq)
    if cur_dist > dist[cur_node]:
        continue
    
    for n, w in graph[cur_node].items():
        d = cur_dist + w
        if d < dist[n]:
            dist[n] = d
            heapq.heappush(pq, (d, n))

print(dist[f] if dist[f] != float('inf') else -1)