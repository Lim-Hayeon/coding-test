# nxm 크기의 얼음 틀
# 구멍이 뚫려 있는 부분은 0, 칸막이가 존재하는 부분은 1로 표시
# 구멍이 뚫려 있는 부분끼리 붙어있는 경우, 연결되어있는 것으로 간주
# dfs로 풀어보쟈

# input : 
# 4 5
# 00110
# 00011
# 11111
# 00000
# output : 3

n,m = map(int, input().split())
icetool = []
for _ in range(n) :
    icetool.append(list(map(int,input())))

def dfs(x,y) :
    if x<0 or x>=n or y<0 or y>=m :
        return False
    if icetool[x][y] == 0 :
        icetool[x][y] = 1
        dfs(x-1,y)
        dfs(x+1,y)
        dfs(x,y-1)
        dfs(x,y+1)
        return True
    return False
cnt = 0
for i in range(n) :
    for j in range(m) :
        if dfs(i,j) == True :
            cnt +=1
print(cnt)

## Queue를 활용하여 문제 해결하기
from collections import deque
n,m = map(int, input().split())
ictool = []
for _ in range(n) :
    icetool.append(list(map(int, input().split())))

def bfs(x,y) :
    if icetool[x][y] == 1:
        return False
    queue = deque()
    queue.append((x,y))
    icetool[x][y] = 1
    while queue :
        x,y = queue.popleft()
        for dx, dy in [(-1,0), (1,0), (0,-1), (0,1)] :
            nx,ny = x+dx, y+dy
            if nx<0 or nx>=n or ny<0 or ny>=m or icetool[nx][ny]==1 :
                continue
            icetool[nx][ny] = 1
            queue.append((nx,ny))
    return True

cnt = 0
for i in range(n):
    for j in range(m):
        if bfs(i, j): # ==True
            cnt += 1
print(cnt)