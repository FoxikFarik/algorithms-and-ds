N, s, t = map(int, input().split())
s -= 1
t -= 1
graph = []
dist = [[float("inf")] * N for _ in range(N)]
for _ in range(N):
    graph.append(list(map(int, input().split())))
for i in range(N):
    for j in range(N):
        if graph[i][j] != -1:
            dist[i][j] = graph[i][j]
        if i == j:
            dist[i][j] = 0
    
for k in range(N):
    for i in range(N):
        for j in range(N):
            if dist[i][k] != float('inf') and dist[k][j] != float('inf'):
                dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])
                
print(dist[s][t] if dist[s][t] != float('inf') else -1)