N = int(input())
graph = []
for _ in range(N):
    graph.append(list(map(int, input().split())))

min_dist = float('inf')
for k in range(N):
    for i in range(N):
        for j in range(N):
            if graph[i][j] == 0:
                if graph[i][k] + graph[k][j] == 2:
                    graph[i][j] = 1

for row in graph:
    print(*row)