# 1-1 : 선택 정렬
# --------------------------------------------------
# 가장 작은 데이터를 선택해 맨 앞에 있는 데이터와 바꾸기
# 시간 복잡도 : O(N^2)

array = [7,5,9,0,3,1,6,2,4,8]
for i in range(len(array)) :
    min_index = i
    for j in range(i+1,len(array)) :
        if array[min_index] > array[j] :
            min_index = j
    array[i], array[min_index] = array[min_index], array[i] 
    # swap
print(array)

# 1-2 : 삽입 정렬
# --------------------------------------------------
# 필요할 때만 위치를 바구므로 데이터가 거의 정렬되어 있을 때 효율적
# 인덱스 0 은 정렬되어있는 것으로 보고 인덱스 1이 어디에 삽입되어야하는지 판단 후 반복
# 시간 복잡도 O(N^2), 최선의 경우 O(N)

array = [7,5,9,0,3,1,6,2,4,8]
for i in range(1,len(array)) :
    for j in range(i,0,-1) :
        if array[j] < array[j-1] :
            array[j], array[j-1] = array[j-1], array[j]
        else :
            break
print(array)

# 1-3 : 퀵 정렬
# --------------------------------------------------
# 핵심: 피벗을 기준으로 "작은 쪽 / 큰 쪽"으로 나누고, 각 구간을 같은 방식으로 반복
# 피벗: 구간의 첫 번째 데이터
#
# [분할 규칙]
# 1. 왼쪽에서부터 피벗보다 "큰" 데이터를 찾음
# 2. 오른쪽에서부터 피벗보다 "작은" 데이터를 찾음
# 3. 안 엇갈렸으면 두 데이터 교환
# 4. 엇갈렸으면 피벗과 "작은 데이터"를 교환 -> 피벗 위치 확정
# 5. 피벗 기준 왼쪽 / 오른쪽 구간을 각각 반복
#
# [1회차] [5,7,9,0,3,1,6,2,4,8], 피벗 5
# 큰 데이터 7, 작은 데이터 4 -> 교환 [5,4,9,0,3,1,6,2,7,8]
# 큰 데이터 9, 작은 데이터 2 -> 교환 [5,4,2,0,3,1,6,9,7,8]
# 큰 데이터 6, 작은 데이터 1 -> 엇갈림, 피벗과 1 교환
# -> [1,4,2,0,3, "5", 6,9,7,8]   (5 고정, 왼쪽은 전부 작고 오른쪽은 전부 큼)
#
# [반복]
# [1,4,2,0,3] -> [0, "1", 2,4,3]
# [0]         -> 원소 1개, 종료
# [2,4,3]     -> ["2", 3,4]
# [6,9,7,8]   -> ["6", 7,8,9]
#
# [전체 흐름]
# [5 7 9 0 3 1 6 2 4 8]
#         │ 피벗 5
# [1 4 2 0 3]  5  [6 9 7 8]
#    │ 피벗 1         │ 피벗 6
#  [0] 1 [2 4 3]     6 [9 7 8]
#           │ 피벗 2         │ 피벗 9
#           2 [4 3]       [8 7] 9
#               │ 피벗 4      │ 피벗 8
#               3 4          7 8
#
# 시간 복잡도: 평균 O(N log N), 최악 O(N^2) 
array = [5,7,9,0,3,1,6,2,4,8]
def quick_sort(array,start, end) : 
    if start >= end : # 원소가 하나면 종료
        return 
    pivot = start
    left = start+1 # 이동할 인덱스
    right = end
    while left <= right :
        while left <= end and array[left] <= array[pivot] :
            left += 1
        while right > start and array[right] >= array[pivot] :
            right -= 1
        if left > right : # 엇갈렸다면
            array[right],array[pivot] = array[pivot], array[right]
        else :
            array[right],array[left] = array[left], array[right]
    quick_sort(array,start,right-1)
    quick_sort(array,right+1,end)
quick_sort(array,0,len(array)-1)

print(array)

# 퀵 정렬2
array = [5,7,9,0,3,1,6,2,4,8]

def quick_sort(array) :
    # 리스트가 하나 이하의 원소를 담고 있다면 종료
    if len(array) <= 1 :
        return array
    pivot = array[0]
    tail = array[1:] # 피봇을 제외한 리스트

    left_side = [x for x in tail if x<= pivot]
    right_side = [x for x in tail if x> pivot]

    return quick_sort(left_side) + [pivot] + quick_sort(right_side)
print(quick_sort(array))

# 1-4 : 계수 정렬
# --------------------------------------------------
# 최악 O(N+K) / N:데이터 개수, K:데이터 최댓값
# 조건1 : 데이터 크기 범위가 제한되어 정수 형태로 표현할 수 있을 때
# 조건2 : 가장 큰 데이터와 가장 작은 데이터의 차이가 크면 사용할 수 없음 (<=1,000,000)
# 1. 최솟값 ~ 최댓값 범위만큼 카운트 리스트 생성 (모두 0으로 초기화)
# 2. 데이터를 하나씩 보며 해당 값의 칸을 +1 (몇 개 나오는지 세기)
# 3. 카운트 리스트를 앞에서부터 읽으며, 값을 개수만큼 출력

array = [7,5,9,0,3,1,6,2,9,1,4,8,0,5,2]
count = [0] * (max(array)+1)

for i in range(len(array)) :
    count[array[i]] += 1
for i in range(len(count)) :
    for j in range(count[i]) :
        print(i, end=' ')
