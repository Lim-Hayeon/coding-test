# 2-1. DFS
# --------------------------------------------------
# DFS : Depth First Serach (깊이 우선 탐색)
# 인접 행렬 : 2차원 배열로 그래프의 연결 관계 표현
INF = 999999999
graph = [
    [0,7,5],
    [7,0,INF],
    [5,INF,0]
]

print(graph)
# [[0, 7, 5], [7, 0, 999999999], [5, 999999999, 0]]

# 인접 리스트 : 리스트로 그래프의 연결 관계 표현
graph = [[] for _ in range(3)]
graph[0].append((1,7)) # 노드 0에 연결된 노드 정보 (노드, 거리)
graph[0].append((2,5))
graph[1].append((0,7))
graph[2].append((0,5))

print(graph)
# [[(1, 7), (2, 5)], [(0, 7)], [(0, 5)]]

# 인접 행렬 장점 : 모든 노드 기록 저장 -> 정보 얻는 속도 빠름
# 인접 행렬 단점 : 불필요한 관계 저장

# 인접 리스트 장점 : 메모리 효율적 사용
# 인접 리스트 단점 : 연결된 데이터 하나씩 확인해야해 정보 얻는 속도 느림

# 2-2. DFS 예제
# --------------------------------------------------
def dfs(graph,v,visited) :
    visited[v] = True
    print(v, end=' ')
    # 현재 노드와 연결된 다른 노드 재귀 방문
    for i in graph[v] :
        if not visited[i] :
            dfs(graph,i,visited)
graph = [
    [], # 노드 0은 없으므로 공백으로 둠
    [2,3,8], # 노드 1이 연결된 노드 2,3,8
    [1,7],
    [1,4,5],
    [3,5],
    [3,4],
    [7],
    [2,6,8],
    [1,7]
]

visited = [False]*9
dfs(graph,1,visited)

# 2-3. BFS 예제
# --------------------------------------------------
from collections import deque

def bfs(graph, start, visited) :
    queue = deque([start])
    visited[start] = True
    while queue :
        # 선입 뽑아 출력
        v = queue.popleft()
        print(v, end = ' ')
        for i in graph[v] :
            if not visited[i] :
                queue.append(i)
                visited[i] = True

visited = [False]*9
bfs(graph, 1, visited)