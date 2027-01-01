# =================================================
#  다익스트라 (Dijkstra) 최단 경로 알고리즘
# =================================================

# 음의 간선이 없는 경우 사용 가능
# 1. 출발 노드 설정
# 2. 최단 거리 테이블을 초기화 (무한(int(1e9)으로)
# 3. 방문하지 않은 노드 중에서 최단 거리가 가장 짧은 노드 선택
# 4. 해당 노드를 거쳐 다른 노드로 가는 비용 계산해 테이블 갱신

# 최단 거리 테이블 : 각 노드에 대한 현재까지의 최단 거리 1차원 리스트에 저장

# (1) ─┬─2─▶ (2)   | 노드 번호 | <1> |   2  |  3  |   4  |  5  |  6  |
#      ├─5─▶ (3)   +----------+-----+------+-----+------+-----+------+
#      └─1─▶ (4)   |   거리   |  0  |  2   |  5  |   1   | 무한 | 무한 |
#                   
# (2) ─┬─3─▶ (3)    방문하지 않은 노드 중에서 최단 거리가 가장 짧은 노드 4
#      └─2─▶ (4)   | 노드 번호 | <1> |   2  |  3  |  <4> |  5  |  6  |
#                   +----------+-----+------+------+-----+-----+------+ 
# (3) ─┬─3─▶ (2)   |   거리   |  0  |  2   |4(1+3)|  1  | 1+1  | 무한 |
#      └─5─▶ (6)   
#                   방문하지 않은 노드 중에서 최단 거리 = 2,5 중 숫자가 작은 2
# (4) ─┬─3─▶ (3)   | 노드 번호 | <1> | <2>  |  3  | <4>  |  5  |  6  |
#      └─1─▶ (5)   +----------+-----+------+------+-----+-----+------+
#                   |   거리   |  0  |  2   |  4  |  1   |  2  | 무한 |
# (5) ─┬─1─▶ (3)   
#      └─2─▶ (6)   갱신 없음. 다음 5
#                   | 노드 번호 | <1> | <2>  |  3  |  <4> |  <5> |  6  |
# (6)  없음          +----------+-----+------+------+-----+-----+------+
#                   |   거리   |  0  |  2   |  3  |  1   |   2  |  4   |
#                   
#                   <3>
#                   | 노드 번호 | <1> | <2>  | <3>  |  <4> |  <5> | <6> |
#                   +----------+-----+------+------+-----+-----+------+
#                   |   거리   |  0  |  2   |  3   |  1   |   2  |  4   |
# 
# 한 단게당 하나의 노드에 대한 최단 거리를 확실하게 찾기 !

# 1-1. 방법1. 간단한 다익스트라 알고리즘
# -------------------------------------
# O(V^2) : V는 노드 개수
# 최단 거리 노드 선택하기 위해 매 단계 순차 탐색 진행

import sys
input = sys.stdin.readline
INF = int(1e9) # 10억, 정수여야하므로 int 함수

n,m = map(int, input().split())
start = int(input()) # 시작 노드
graph = [[] for i in range(n+1)] # 노드 1~n 까지 생성
visited = [False] * (n+1)
distance = [INF] * (n+1)

# 간선 정보 입력 받기
for _ in range(m) :
    a,b,c = map(int, input().split()) # 노드 a에서 b로 가는 비용 c
    graph[a].append((b,c)) # 이중 리스트 [[][(2,2)]] -> 1에서 2로 가는 비용 2

def smallest_node() :
    min_value = INF
    index = 0
    for i in range(1,n+1) :
        if distance[i] < min_value and not visited[i] :
            min_value = distance[i]
            index = i
    return index

def dijkstra(start) :
    distance[start] = 0
    visited[start] = True
    for j in graph[start] : # graph[start] = (연결된 노드, 비용)
        distance[j[0]] = j[1] # start와 연결된 노드 전부 바로 갔을 떄의 비용으로 변경
    for i in range(n-1) : # start 제외 노드만큼
        now = smallest_node() # 가장 distance 리스트 값이 짧은 노드
        visited[now] = True
        for j in graph[now]:
            cost = distance[now] + j[1]
            if cost < distance[j[0]] : # 현재 distance 와 now를 거쳐왔을 때의 cost 비교
                distance[j[0]] = cost

dijkstra(start)

for i in range(1,n+1) :
    if distance[i] == INF :
        print("무한")
    else:
        print(distance[i])

# 1-2. 방법2. 개선된 다익스트라 알고리즘
# -------------------------------------
# O(ElogV) : E는 간선의 수, V는 노드의 수
# heap 자료구조 사용

# 1-2-1. heap 
# -------------------------------------

#    자료구조     | 추출
# -----------------------------------
#     Stack      | 선입후출
#     Queue      | 선입선출
# Priority Queue | 우선순위 높은 데이터 먼저 -> heap
# 
# 첫 번째 원소를 기준으로 우선순위 매겨짐
# min_heap : 값이 낮은 데이터 먼저 삭제
# max_heap : 값이 높은 데이터 먼저 삭제

# [시간 복잡도]        삽입        삭제
#   리스트            O(1)        O(N)
#   힙(heap)         O(logN)     O(logN)

# [순서 주의]
# - graph 안: (노드, 거리)
# - 큐 안:    (거리, 노드)  ← 첫 번째 값 기준으로 정렬
# 거리가장 짧은 노드 선택

import heapq
import sys
input = sys.stdin.readline
INF = int(1e9)

n,m = map(int, input().split())
start = int(input())
graph = [[] for i in range(n+1)]
distance = [INF] * (n+1)

for _ in range(m) :
    a,b,c = map(int, input().split())
    graph[a].append((b,c))

def dijkstra(start) :
    q = []
    heapq.heappush(q,(0,start)) # heapq 안에서는 (cost, node)
    distance[start] = 0
    while q : # visited는 필요 없어짐
        dist, now = heapq.heappop(q)  # 거리가 가장 짧은 것을 꺼냄
        # 이미 더 짧은 길로 처리한 노드면 무시
        if distance[now] < dist : # 이전 버전 distance가 q에 존재할 수 있음 
            #(1,3),(10,3) (1,3)이 꺼내지고 막판에 (10,3)이 남게됨. 처리하면 안되니까 continue
            continue
        for i in graph[now] :
            cost = dist + i[1]
            if cost < distance[i[0]] :
                distance[i[0]] = cost
                heapq.heappush(q,(cost,i[0]))

dijkstra(start)

for i in range(1,n+1) :
    if distance[i] == INF :
        print("무한")
    else:
        print(distance[i])