# 1-1. Sequential Search (순차 탐색)
# --------------------------------------------
# 리스트 내 특정 데이터 찾기 위해 앞에서부터 하나씩
# 시간 복잡도 최악 : O(N)

# 3 hayeon
# minwoo yumyum hayeon

def sequential_search(n,target,array) :
    for i in range(n) :
        if array[i] == target :
            return i+1

# 생성할 원소 개수 입력한 다음 한 칸 띄고 타깃 문자열 입력
input_data = input().split()
n = int(input_data[0])
target = int(input_data[1])
array = input().split()
sequential_search(n,target,array)

# 1-2. Binary Search (이진 탐색)
# --------------------------------------------
# 데이터가 정렬되어 있어야만 사용 가능
# 변수 = 시작점, 끝점, 중간점(소수점 버림)
# 시간 복잡도 : O(logN)

# input
#   10 7
#   1 3 5 7 9 11 13 15 17 19

# 재귀함수를 이용한 이진 탐색
def binary_search(array,target,start,end) :
    if start>end:
        return None
    mid = (start+end) // 2
    if target == array[mid] :
        return mid+1
    elif target < array[mid] :
        return binary_search(array,target,start,mid-1)
    else :
        return binary_search(array,target,mid+1,end)

n, target = map(int,input().split())
array = list(map(int,input().split()))

print(binary_search(array,target,0,n-1))

# 반복문을 이용한 이진 탐색

def binary_search(array,target,start,end) :
    while start<=end :
        mid = (start+end) // 2
        if target == array[mid] :
            return mid+1
        elif target < array[mid] :
            end = mid - 1
        else : 
            start = mid + 1

n, target = map(int,input().split())
array = list(map(int,input().split()))

print(binary_search(array,target,0,n-1))

# 1-3. Tree (트리 자료구조)
# --------------------------------------------
# 루트 노드 : 트리의 최상단
# 단말 노드 : 트리의 최하단
# 서브 트리 : 트리의 일부
# 트리는 계층적이고 정렬된 데이터에 적합

# sys 한 줄 입력받아 출력
import sys
input_data = sys.stdin.readline().rstrip()
print(input_data)