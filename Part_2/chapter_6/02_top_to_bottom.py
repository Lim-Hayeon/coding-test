# 첫째 줄에 수열에 속해있는 수의 개수 N 주어짐
# 둘째 줄에서부터 N+1 번째 줄까지 N개의 수 입력
# 내림차순으로 정렬된 결과를 공백으로 구분하여 출력

# input
# 3
# 15
# 27
# 12

# output : 27 15 12

n = int(input())
list = []
for i in range(n) :
    list.append(i)
print(list)

list.sort(reverse=True)
# list = sorted(array, reverse=True)

for n in list :
    print(n, end=' ')
# print(*list)
# *은 리스트를 풀어서 출력해줌