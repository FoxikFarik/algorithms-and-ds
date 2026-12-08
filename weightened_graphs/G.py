N = int(input())
graph = []
for _ in range(N):
    graph.append(list(map(int, input().split())))

min_dist = float('inf')
for k in range(N):
    for i in range(N):
        for j in range(N):
            if graph[i][k] != float('inf') and graph[k][j] != float('inf'):
                graph[i][j] = min(graph[i][j], graph[i][k] + graph[k][j])
                if i != j:
                    min_dist = min(graph[i][j], min_dist)

inf_cycle = False
for i in range(N):
    if graph[i][i] < 0:
        inf_cycle = True
        break
print(-1 if inf_cycle else min_dist)