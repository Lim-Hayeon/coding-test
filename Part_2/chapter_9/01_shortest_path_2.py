# =================================================
#  플로이드 워셜 알고리즘
# =================================================
# 
# - 모든 노드 → 모든 노드 최단 거리를 구함
# - 거리 표는 2차원 리스트: graph[a][b] = a에서 b까지 거리
# - 처음 값: 자기 자신 0, 직행 간선은 비용, 나머지 무한
# - 다이나믹 프로그래밍
# - 시간 복잡도 O(N³) → 노드가 적을 때 사용

# [다익스트라와 비교]
# - 다익스트라: 한 곳 → 모든 곳, 1차원 리스트, 그리디
# - 플로이드 워셜: 모든 곳 → 모든 곳, 2차원 리스트, DP

# [핵심]
# - "k번 노드를 거쳐 가면 더 짧아?"를 모든 (a, b)에 대해 확인
# - 점화식: D[a][b] = min(D[a][b], D[a][k] + D[k][b])
# - 자신 : D[i][i] = 0  /  연결X : D[i][j] = INF

# 1번 노드를 거치는 방법 or 그냥 가는 방법 cost가 적은 쪽 선택
# 1~n번 노드까지 반복
# mint(D[2][3], D[2][1]+D[1][3])

INF = int(1e9)

n,m = map(int, input().split()) # n(노드 수), m(간선 수)
graph = [[INF] * (n+1) for _ in range(n+1)] # (n+1)x(n+1) 2차원 그래프 생성

for a in range(1,n+1) : # 같은 노드끼리 cost는 0
    for b in range(1,n+1) :
        if a==b :
            graph[a][b] = 0

for _ in range(m) :
    a,b,c = map(int, input().split())
    graph[a][b] = c

for k in range(1,n+1) :
    for a in range(1,n+1) :
        for b in range(1,n+1) :
            graph[a][b] = min(graph[a][b], graph[a][k]+graph[k][b])

for a in range(1,n+1) :
    for b in range(1,n+1) :
        if graph[a][b] == INF :
            print("무한", end=' ')
        else :
            print(graph[a][b], end=' ')
    print()