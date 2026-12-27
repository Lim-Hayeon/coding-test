# 가로 길이 n, 세로 길이 2
# 1x2, 2x1, 2x2로 채우고자 함 (세로x가로)
# 바닥을 채운은 모든 경우의 수

# input : 3
# ouput : 5

# mayeon's think
# 1x2는 무조건 짝수개 있어야 함. 2x2와 동일
n = int(input())
d = [0] * (n+1)
d[1] = 1
d[2] = 3
for i in range(3,n+1) :
    d[i] = ( d[i-1] + d[i-2]*2 ) % 796796
print(d[n])