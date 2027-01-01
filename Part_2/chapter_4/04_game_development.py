# [게임 개발]
# N x M 맵, 각 칸은 육지(0) 또는 바다(1), 테두리는 전부 바다
# 캐릭터는 상하좌우로 이동, 방향: 0 북, 1 동, 2 남, 3 서
#
# 규칙
# 1. 현재 방향 기준 왼쪽부터 차례대로 갈 곳을 정함
# 2. 왼쪽에 안 가본 육지가 있으면 회전 후 한 칸 전진,
#    없으면 회전만 하고 1번으로
# 3. 네 방향 모두 가봤거나 바다면, 방향 유지한 채 뒤로 한 칸
#    뒤가 바다면 종료
#
# 입력: N M / x y 방향 (0부터 시작) / 맵 N줄
# 출력: 방문한 칸의 수

# 4 4
# 1 1 0
# 1 1 1 1
# 1 0 0 1
# 1 1 0 1
# 1 1 1 1

# output : 3

n, m = map(int, input().split())
x, y, dir = map(int, input().split())
direction = [0,1,2,3]
dx = [-1,0,1,0]
dy = [0,1,0,-1]
cnt = 1
# 0:북, 1:동, 2:남, 3:서

d = [[0]*m for i in range(n)] # 갔던 곳인지?
array = [] # 1:바다, 0:육지
for _ in range(n) :
    array.append(list(map(int, input().split())))

while True : 
    d[x][y] = 1 # 들른 곳
    for i in range(1,5) :
        dir = direction[dir-1] # 왼쪽 돌아보기
        nx,ny = x+dx[dir] , y+dy[dir]
        if 0 <= nx < n and 0 <= ny < m and array[nx][ny] == 0 and d[nx][ny] == 0:
            x,y = nx, ny
            cnt += 1
            break
    else :
        nx,ny = x+dx[dir-2], y+dy[dir-2]
        if array[nx][ny] == 0 :
            x,y = nx, ny
        else :
            break
print(cnt)


## 답지
n, m = map(int, input().split())
x, y, direction = map(int, input().split())
dx = [-1,0,1,0]
dy = [0,1,0,-1]
d = [[0]*m for i in range(n)] # 갔던 곳인지?
array = [] # 1:바다, 0:육지
for _ in range(n) :
    array.append(list(map(int, input().split())))
d[x][y] = 1

# 왼쪽으로 회전
def turn_left() :
    global direction
    direction -= 1
    if direction == -1 :
        direction = 3

# 시뮬레이션 시작
count = 1
turn_time = 0
while True :
    turn_left()
    nx = x + dx[direction]
    ny = y + dy[direction]

    if d[nx][ny] == 0 and array[nx][ny] == 0 :
        d[nx][ny] = 1
        x,y = nx,ny
        count += 1
        turn_time = 0
        continue
    else :
        turn_time += 1
    if turn_time == 4:
        nx = x - dx[direction]
        ny = y - dy[direction]
        if array[nx][ny] ==0 :
            x,y = nx,ny
        else : 
            break
        turn_time = 0
print(count)


n,m = map(int, input().split())
x,y,dir = map(int, input().split())

array = []
for i in range(n) :
    array.append(list(map(int, input().split())))

# "U","R","D","L"
direction = [0,1,2,3]
dx = [-1,0,1,0]
dy = [0,1,0,-1]
d = [[0]*m for i in range(n)]
# 가본적 있는지?
cnt = 1
d[x][y] = 1
while True :
    for i in range(4) :
        dir = direction[dir-1]
        nx,ny = x+dx[dir], y+dy[dir]
        if 0 <= nx < n and 0 <= ny < m and d[nx][ny] == 0 and array[nx][ny] == 0 :
            x,y = nx,ny
            d[x][y] = 1
            cnt += 1
            break
    else :
        nx,ny = x + dx[dir-2], y + dy[dir-2]
        if array[nx][ny] == 1 :
            break
        x,y = nx,ny
print(cnt)