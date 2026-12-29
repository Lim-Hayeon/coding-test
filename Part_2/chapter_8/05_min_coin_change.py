# n가지 화폐 종류
# 개수 최소한으로 해서 가치의 합이 m이 되도록
# 사용한 화폐의 구성은 같지만 순서가 다른 것은 같은 거으로 구분
# 불가능한 경우 -1 출력

# input
# 2 15 (n,m)
# 2
# 3
# ouput : 5

n,m = map(int,input().split())
array = []
for i in range(n) :
    array.append(int(input()))
d = [10001] * (m+1)
d[0] = 0

for i in range(1,m+1) :
    for mon in array :
        if i - mon >= 0 :
            d[i] = min(d[i],d[i-mon]+1)

if d[m] == 10001 :
    print(-1)
else :
    print(d[m])


# 답지
d = [10001] * (m + 1)
d[0] = 0
for i in range(n):
    for j in range(array[i], m + 1):
        if d[j - array[i]] != 10001:
            d[j] = min(d[j], d[j - array[i]] + 1)

if d[m] == 10001:
    print(-1)
else:
    print(d[m])