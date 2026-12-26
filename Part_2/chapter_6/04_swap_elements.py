# A,B 두 배열은 n개의 원소
# 최대 k번의 바꿔치기 가능
# 배열 A의 모든 원소 합 최대 되도록

n,k = map(int, input().split())
A = list(map(int, input().split()))
B = list(map(int, input().split()))

A.sort()
B = sorted(B, reverse=True)

for i in range(k) :
    if A[i] < B[i] :
        A[i] , B[i] = B[i], A[i]
print(sum(A))