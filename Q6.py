import heapq
import math

graph = {
    "KTM": {"JA":0.90, "JB":0.80},
    "JA": {"KTM":0.90, "PH":0.95, "BS":0.70},
    "JB": {"KTM":0.80, "JA":0.60, "BS":0.90},
    "PH": {"JA":0.95, "BS":0.85},
    "BS": {"JA":0.70, "JB":0.90, "PH":0.85}
}

def safest_path(graph, start):

    dist = {node: float('inf') for node in graph}
    dist[start] = 0

    pq = [(0,start)]

    while pq:
        current_dist,node = heapq.heappop(pq)

        for neighbor,prob in graph[node].items():

            weight = -math.log(prob)
            new_dist = current_dist + weight

            if new_dist < dist[neighbor]:
                dist[neighbor] = new_dist
                heapq.heappush(pq,(new_dist,neighbor))

    return dist

print(safest_path(graph,"KTM"))