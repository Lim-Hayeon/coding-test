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
from itertools import permutations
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