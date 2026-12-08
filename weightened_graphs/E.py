N = int(input())
d, v = map(int, input().split())

dist = {i: float('inf') for i in range(1, N+1)}
dist[d] = 0
R = int(input())
graph = {i: [] for i in range(1, N+1)}
visited = {i: False for i in range(1, N+1)}
for _ in range(R):
    u, ts, n, tf = map(int, input().split())
    graph[u].append((n, ts, tf))

for _ in range(N):
    min_dist = float('inf')
    min_index = -1
    for i in range(1, N+1):
        if not visited[i] and dist[i] < min_dist:
            min_dist = dist[i]
            min_index = i
            
    if min_index == -1:
        break
    
    visited[min_index] = True
    for n, ts, tf in graph[min_index]:
        if dist[min_index] <= ts:
            new_dist = tf
            if new_dist < dist[n]:
                dist[n] = new_dist

print(dist[v] if dist[v] != float('inf') else -1)