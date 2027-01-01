# [상하좌우]
# N x N 격자, 좌측 상단 (1, 1), 우측 하단 (N, N)
# (1, 1)에서 출발해 이동 계획서대로 한 칸씩 이동
# L: 왼쪽, R: 오른쪽, U: 위, D: 아래
# 격자를 벗어나는 이동은 무시
#
# 입력: 첫 줄 N, 둘째 줄 이동 계획 (공백 구분)
# 출력: 최종 위치 (행 열)

# 내 답
n = int(input())
plans = list(input().split())

dir = ["L", "R", "U", "D"]
dx = [0, 0, -1, 1]
dy = [-1, 1, 0, 0]
x,y = 1,1

for plan in plans:
    i = dir.index(plan)
    nx, ny = x + dx[i], y + dy[i]
    if 1 <= nx and nx <= n and 1 <= ny and ny <= n:
        x, y = nx, ny
print(x,y)

# 정답지
n = int(input())
plans = list(input().split())

dir = ["L", "R", "U", "D"]
dx = [0, 0, -1, 1]
dy = [-1, 1, 0, 0]
x,y = 1,1

for plan in plans :
    for i in range(len(dir)) :
        if plan == dir[i] :
            nx = x + dx[i]
            ny = y + dy[i]
    if nx < 1 or ny < 1 or nx > n or ny > n:
        continue

    x,y = nx, ny
print(x,y)

# [상하좌우]
# N x N 격자, 좌측 상단 (1, 1), 우측 하단 (N, N)
# (1, 1)에서 출발해 이동 계획서대로 한 칸씩 이동
# L: 왼쪽, R: 오른쪽, U: 위, D: 아래
# 격자를 벗어나는 이동은 무시
#
# 입력: 첫 줄 N, 둘째 줄 이동 계획 (공백 구분)
# 출력: 최종 위치 (행 열)


n = int(input())
array = list(input().split())

dir = ["L", "R", "U", "D"]
dx = [0,0,-1,1]
dy = [-1,1,0,0]
x,y = 1,1
for i in array :
    nx = x + dx[dir.index(i)]
    ny = y + dy[dir.index(i)]
    if nx <= 0 or nx > n or ny <= 0 or ny > n :
        continue
    else :
        x,y = nx, ny
print(x, y)