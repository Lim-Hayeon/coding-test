# 식량 창고는 일직선으로 이어져 있음
# 메뚜기 정찰병들은 인접한 식량 창고 공격 받으면 바로 알 수 있음
# 들키지 않으려면 최소 한 칸 이상 떨어진 식량 창고 약탈해야함

# input
# 4
# 1 3 1 5
# output : 8

# hayeon's think
# d[i]는 d[i-2]에서 끝 2개를 O,X / X,O 중 max

x = int(input())
array = [0]
array.extend(list(map(int, input().split())))
d = [0] * (x+1)

d[1] = array[1]
d[2] = max(array[1],array[2])
for i in range(3,x+1) :
    d[i] = max(d[i-2]+array[i-1], d[i-2]+array[i])
    ## 오답노트 참고
print(d[x])

# 정답
x = int(input())
array = [0]
array.extend(list(map(int, input().split())))
d = [0] * (x+1)

d[1] = array[1]
d[2] = max(array[2], array[1])

for i in range(3, x+1):
    # 안 터는 경우: d[i-1] -> i번째가 
    # 터는 경우   : d[i-2] + array[i]
    d[i] = max(d[i-1], d[i-2] + array[i])

print(d[x])


# [오답 노트] 개미 전사
#
# 내 코드
#   d[i] = max(d[i-2]+array[i-1], d[i-2]+array[i])
#
# 착각한 점
#   i-2까지는 무조건 d[i-2]를 따르고,
#   (i-1, i)는 OX / XO 중 큰 것만 고르면 된다고 생각함   (O: 털기, X: 안 털기)
#
# 틀린 이유
#   d[i-2]에는 i-2번째를 턴 경우가 들어 있을 수 있음
#   → OX(i-1을 털기)를 붙이면 i-2, i-1을 연달아 털게 됨
#   반례: 1 5 1 → 내 코드 6, 정답 5
#
# 올바른 생각 : i번째를 터냐 안 터냐로 나눔
#   안 턴다 : d[i-1]              (i-1까지의 최선 그대로)
#   턴다    : d[i-2] + array[i]   (i-1은 건너뜀)
#
#   d[i] = max(d[i-1], d[i-2] + array[i])