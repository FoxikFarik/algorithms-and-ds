import sys
import heapq
from array import array

INF = 2009000999
read = sys.stdin.buffer.readline

NUM = int(read())

for _ in range(NUM):
    N, M = map(int, read().split())

    graph = [[] for _ in range(N)]

    for _ in range(M):
        s, f, w = map(int, read().split())

        graph[s].append(f)
        graph[s].append(w)

        graph[f].append(s)
        graph[f].append(w)

    # Преобразуем списки в компактные массивы
    graph = [array('i', edges) for edges in graph]

    dist = [INF] * N
    start = int(read())
    dist[start] = 0

    pq = [(0, start)]

    while pq:
        cur_dist, cur_node = heapq.heappop(pq)

        if cur_dist > dist[cur_node]:
            continue

        edges = graph[cur_node]

        for i in range(0, len(edges), 2):
            n = edges[i]
            w = edges[i + 1]

            d = cur_dist + w

            if d < dist[n]:
                dist[n] = d
                heapq.heappush(pq, (d, n))

    print(*dist)