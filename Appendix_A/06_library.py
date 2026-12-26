# 1-1. 내장 함수
# --------------------------------------------------
result = sum([1,2,3,4,5])
print(result)
result = min(7,3,5,2)
print("최대값 : " , result)
result = max(7,3,5,2)
print("최소값 : " , result)
result = eval("(3+5)*7")
print("계산값 : ", result)
result = sorted([9,1,8,5,4])
print("정렬값 : ", result)
result = sorted([9,1,8,5,4], reverse = True)
print("역정렬값 : ", result)

result = sorted([("율곡이이",1000), ("이순신",10000),("신사임당",50000)], key = lambda x:x[1], reverse = True)
print(result)

# 1-2. itertools
# --------------------------------------------------
# permutations(iteral,r) : r개 뽑아 나열하는 모든 경우의 수 (순열)
from itertools import permutations # itertools 모듈에서 permutations 뽑아옴
data = ["A","B","C"]
result = list(permutations(data,3))
print(result)

# combinations(iterable,r) : r개 뽑아 순서 없이 나열하는 경우의 수 (조합)
from itertools import combinations
result = list(combinations(data,2))
print(result)

# product(iteralbe,repeat=r) : 중복 허용하여 r개 뽑아 순열 구하기
from itertools import product
result = list(product(data,repeat=2))
print(result)

# combinations_with_replacement(iteralbe,repeat=r) : 중복 허용하여 r개 뽑아 조합 구하기
from itertools import combinations_with_replacement
result = list(combinations_with_replacement(data,2))
print(result)

import heapq
def heapsort(iterable) :
    h = []
    result = []
    for value in iterable :
        heapq.heappush(h, value)
    print(h)
    for _ in range(len(h)) :
        result.append(heapq.heappop(h))
    return result
result = heapsort([1,3,5,7,9,2,4,6,8,0])
print(result)

# 1-4. bisect
# --------------------------------------------------
# bisect_left(a,x) : 정렬된 순서를 유지하면서 리스트 a에 데이터 x 를 삽입할 가장 왼쪽 인덱스
# bisect_right(a,x) : 정렬된 순서를 유지하면서 리스트 a에 데이터 x 를 삽입할 가장 오른쪽 인덱스

from bisect import bisect_left, bisect_right
a = [1,2,4,4,8]
x = 4

print(bisect_left(a,x))
print(bisect_right(a,x))

# 값이 특정 범위에 속하는 원소의 개수 구할 수 있음
def count_by_range(a, left_value, right_value) :
    right_index = bisect_right(a,right_value)
    left_index = bisect_left(a,left_value)
    return right_index - left_index

a = [1,2,3,3,3,3,4,4,8,9]

print(count_by_range(a,4,4)) #8-6
print(count_by_range(a,-1,3)) #6-0

# 1-5. collections
# --------------------------------------------------
# deque : 양쪽에서 넣고 뺄 수 있는 큐

from collections import deque

data = deque([2,3,4])
data.appendleft(1)
data.append(5)

print(data)
print(list(data))