# ==================================================
# 예제
# ==================================================

# 2-1. 큰 수의 법칙
# --------------------------------------------------
# 배열의 크기 N, 숫자가 더해지는 횟수 M, K번 중복 가능
# 첫 째주에 N , M, K 의 자연수가 주어짐, 자연수는 공백으로 구분
# 둘 째주 N개 자연수, 공백으로 구분
# K <= M
# 배열의 원소를 M번 더해 가장 큰 수를 만듦 
# 단, 배열의 특정 인덱스의 수는 연속해서 K번까지만 더할 수 있음
# (같은 수를 다시 쓰는 건 가능, 서로 다른 인덱스면 값이 같아도 다른 수로 봄)

# input:
# 5 8 3
# 2 4 6 5 4
# ouput : 46

# 과정1
def bignum () : 
    n,m,k = map(int,input().split())
    data = list(map(int,input().split()))
    data.sort(reverse = True)
    first = data[0]
    second = data[1]
    total = 0
    while True :
        for i in range(k) :
            if m == 0 :
                break
            total += first
            m -= 1
        if m == 0 :
            break
        total += second
        m -= 1
    print(total)

bignum()

# 과정2
def bignum2 () :
    n,m,k = map(int, input().split())
    data = list(map(int, input().split()))

    data.sort(reverse = True)
    first = data[0]
    second = data[1]

    countf = k*(m//(k+1)) + m%(k+1)

    total = 0
    total += countf * first
    total += (m-countf) * second
    print(total)


bignum2()
