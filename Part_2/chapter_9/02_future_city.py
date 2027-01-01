# 노드 1에서 K에서 X로 이동하고자함.
# 노드끼리의 cost는 1이고 양방향
# 첫 째줄: n(노드 수), m(간선 수)
# 둘 째줄 ~ m+1: 연결된 노드의 번호
# m+2 째줄: x,k
# 갈 수 없다면 -1 출력

# input :
#   5 7
#   1 2
#   1 3
#   1 4
#   2 4
#   3 4
#   3 5
#   4 5
#   4 5
# ouput :
#   3

import sys
input = sys.stdin.readline
INF = int(1e9)

n,m = map(int, input().split())
graph = [[INF]*(n+1) for i in range(n+1)]

for i in range(1,n+1) :
    graph[i][i] = 0

for i in range(m) :
    a,b = map(int, input().split())
    graph[a][b],graph[b][a] = 1,1


for k in range(1,n+1) :
    for i in range(1,n+1) :
        for j in range(1,n+1) :
            graph[i][j] = min(graph[i][j], graph[i][k]+graph[k][j])

x,k = map(int, input().split())

dist = graph[1][k]+graph[k][x]
if dist >= INF :
    print(-1)
else :
    print(dist)