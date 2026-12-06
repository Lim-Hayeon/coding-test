# ==================================================
# 조건문
# ==================================================

'''
if 조건문 1 :
    조건문 1이 True일 때 실행되는 코드
elif 조건문 2 :
    조건문 2가 True일 때 실행되는 코드
else :
    위의 모든 조건문이 False일 때 실행되는 코드
'''

# 1-1. 비교, 논리 연산자
# --------------------------------------------------
# if else 문 한 줄에 작성 가능
score = 85
if score >= 80 : result = "Success"
else : result = "Fail"
print(result)

result = "Success" if score >=80 else "Fail"
print(result)

# 삼항 연산자 (conditional expression)
# 값1 if 조건 else 값2
a = [1,2,3,4,5,5,5]
remove_set = {3,5}

result = [i for i in a if not i in remove_set]
print(result)