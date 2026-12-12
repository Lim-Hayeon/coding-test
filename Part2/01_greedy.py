# ==================================================
# 예제
# ==================================================

# 3-1. 거스름돈
# --------------------------------------------------
# 거스름돈이 N 원일 떄, 거슬러 줘야할 동전의 최소 개수  (500, 100, 50, 10원)
n = 1260
count = 0

coin_type = [500,100,50,10]
for coin in coin_type :
    count += n // coin
    n %= coin # a %= b : a에서 b를 나눈 나머지 값 a
print(count)





def greedy(n) :
    count = 0
    coins = [500,100,50,10]
    for coin in coins :
        count += n//coin
        n %= coin
    print(count) 
greedy(1260)