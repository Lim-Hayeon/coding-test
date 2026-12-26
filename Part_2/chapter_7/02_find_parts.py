# N : 전자 매장 전체 부품 수
# N개의 정수 입력 (부품의 고유 번호)
# M : 손님이 사고 싶어하는 부품 수
# M개의 정수 입력
# 공백으로 구분하며 부품 존재시 yes, 없으면 no

# input :
# 5
# 8 3 7 9 2
# 3
# 5 7 9
# output : no yes yes

# 2-1 : 이진 탐색 이용
# ---------------------------------
def binary(array,target,start,end) :
    while start<=end :
        mid = (start+end) // 2
        if target == array[mid] :
            return "yes"
        elif target < array[mid] :
            end = mid - 1
        else :
            start = mid + 1
    return "No"

n = int(input()) 
array = list(map(int, input().split()))
array.sort()
m = int(input())
x = list(map(int, input().split()))

for target in x :
    print(binary(array,target,0,len(array)-1), end=' ')

# 2-2 : 계수 정렬 이용
# ---------------------------------
n = int(input()) 
array = [0 for i in range(10000)]
for i in input().split() :
    array[int(i)] += 1

m = int(input())
buy = list(map(int, input().split()))

for j in buy :
    if array[j] >= 1 :
        print("yes", end=' ')
    else :
        print("no", end=' ')

# 2-3 : 집합 자료형 이용
# ---------------------------------
# 개수가 아닌 있는지 없는지만 필요한 경우에는 set 효율적
n = int(input()) 
array = set(map(int, input().split()))

m = int(input())
buy = list(map(int, input().split()))

for j in buy :
    if j in array :
        print("yes", end=' ')
    else :
        print("no", end=' ')