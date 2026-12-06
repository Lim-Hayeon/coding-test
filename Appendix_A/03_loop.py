# ==================================================
# 1. while 문
# ==================================================
# 1부터 9의 합 = 45
i = 1
result = 0
while i <= 9: 
    result += i
    i += 1
print(result)

# 1부터 9까지 홀수의 합
i = 1
result = 0
while i <= 9 :
    if i % 2 == 1 :
        result += i
    i += 1
print(result)

# ==================================================
# 2. for 문
# ==================================================
#1부터 9의 합
sum = 0
for i in range(1,10) :
    sum += i
print(sum)

#score 80이상인 경우 합격
scores = [90, 85, 77, 65, 97]
for i in range(len(scores)) :
    if scores[i] >= 80 :
        print(i+1 , "번 학생은 합격입니다.")

# continue : 반복문의 처음으로 회귀
# 2,4번 학생은 블랙리스트 -> 탈락
scores = [90, 85, 77, 65, 97]
cheating_list = {2,4}
for i in range(len(scores)) :
    if i+1 in cheating_list :
        continue
    elif scores[i] >= 80 :
        print(i+1 , "번 학생은 합격입니다.")
