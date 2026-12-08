N, S, F = map(int, input().split())
S -= 1
F -= 1
graph = []
for _ in range(N):
    graph.append(list(map(int, input().split())))

dist = [float('inf')] * N
dist[S] = 0
visited = [False] * N
pred = [-1] * N

for _ in range(N):
    min_dist = float('inf')
    min_index = -1
    for i in range(N):
        if not visited[i] and dist[i] < min_dist:
            min_dist = dist[i]
            min_index = i
    
    if min_index == -1:
        break
    
    visited[min_index] = True
    for i in range(N):
        if graph[min_index][i] >= 0:
            new_dist = dist[min_index] + graph[min_index][i]
            if new_dist < dist[i]:
                dist[i] = new_dist
                pred[i] = min_index
    
path = [F]
ver = pred[F]
while ver != -1:
    path.append(ver)
    ver = pred[ver]
if path[-1] == S:
    for el in path[::-1]:
        print(el+1, end=" ")
else:
    print(-1)