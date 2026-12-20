# nxm 크기의 얼음 틀
# 구멍이 뚫려 있는 부분은 0, 칸막이가 존재하는 부분은 1로 표시
# 구멍이 뚫려 있는 부분끼리 붙어있는 경우, 연결되어있는 것으로 간주
# dfs로 풀어보쟈

# input : 
# 0010
# 00011
# 11111
# 00000
# output : 3

n,m = map(int, input().split())
graph = []
for _ in range(1,n+1) :
    graph.append(list(map(int, input().split())))

print(graph)