# - 도시 N개, 단방향 통로 M개
# - X→Y 통로가 있으면 X에서 Y로 전보를 보낼 수 있고, Z만큼 걸림
# - 반대 방향(Y→X)은 통로가 따로 있어야 함
# - 도시 C에서 전보를 보내 최대한 많은 도시로 퍼뜨림
#
# [구할 것]
# - 전보를 받는 도시 수 (C는 제외)
# - 모두 받을 때까지 걸리는 시간
#
# [입력]
# - 첫 줄: N M C
# - 다음 M줄: X Y Z
# Input:
#   3 2 1
#   1 2 4
#   1 3 2
# Ouput : 2 4

import sys
import heapq
input = sys.stdin.readline
INF = int(1e9)

n,m,c = map(int,input().split())
graph = [[] for i in range(n+1)]
distance = [INF] * (n+1)

for i in range(m) :
    x,y,z = map(int,input().split())
    graph[x].append((y,z))

def dijkstra(start) :
    q = []
    distance[start] = 0
    heapq.heappush(q,(0,start)) # 거리,노드
    while q:
        dist, now = heapq.heappop(q)
        if distance[now] < dist :
            continue
        for i in graph[now] : #(노드,거리)
            cost = distance[now]+i[1]
            if cost < distance[i[0]] :
                distance[i[0]] = cost
                heapq.heappush(q,(cost,i[0]))

dijkstra(c)

print(sum(1 for dis in distance if dis<INF)-1, end=' ')
print(max(dis for dis in distance if dis<INF))