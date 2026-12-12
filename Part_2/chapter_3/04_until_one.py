# n, k를 받고 두가지 선택 가능
# 1. n에서 1 빼기
# 2. n에서 k 나누기 (나누어 떨어질 때만 가능)
# n을 1로 만들 때 수행해야하는 최소 횟수

# 내 답
n, k = map(int, input().split())
count = 0

while True : 
    if n == 1 :
        break
    if n % k == 0 :
        n //= k
        count += 1
    else :
        n -= 1
        count += 1

print(count)

# 정답
n,k = map(int, input().split())
count = 0

while n >= k :
    while n % k != 0:
        n -= 1
        count += 1
    n //= k
    count += 1

while n > 1 :
    n-=1
    result += 1

print(count)