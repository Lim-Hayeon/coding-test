# 학생 수 N 입력
# 학생의 이름을 나타내는 문자열 A와 성적 정수 B가 공백으로 구분
# 모든 학생 이름을 성적이 낮은 순서대로, 동일한 경우는 랜덤

# input :
# 2
# 홍길동 95
# 이순신 77

n = int(input())
list = []
for i in range(n) :
    input_data = input().split()
    list.append((input_data[0], int(input_data[1])))
print(list)

list = sorted(list,key = lambda x : x[1])
# sorted(students, key=lambda x: x[1], reverse=True)   
#   점수 높은 순
# sorted(students, key=lambda x: (-x[1], x[0]))
#   점수 높은 순, 같으면 이름순
#   - 는 숫자에만 붙일 수 있음
# sorted(words, key=len)
#   길이순 (함수가 이미 있으면 lambda 불필요)

for i in list :
    print(i[0], end = ' ')

print(*(i[0] for i in list))
# print(i[0] for i in list)
# print는 받은 걸 그대로 출력하는데 받은 것이 "for 문" 꺼내는 장치
# 값을 꺼내주기 위해서는 ()로 묶고 앞에 *