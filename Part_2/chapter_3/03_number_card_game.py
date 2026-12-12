# n, m 은 n행 m열의 카드
# 각 행의 가장 작은 수들 중에서 가장 큰 수를 출력해라

n,m = map(int, input().split())
result = 0

for i in range(n) :
    data = list(map(int, input().split()))
    min_max = min(data)
    result = max(min_max, result)

print(min_max)