'''
def 함수명 (매개변수) :
    실행할 코드
    return 반환값
'''

# 매개변수 지칭해서 값 넣을 수 있음
def add(a,b) :
    print(a+b)
add(b=3, a=7)

# global : 함수 안에서 함수 밖 데이터 사용하는 경우
a = 0
def func() :
    global a
    a += 1

for i in range(10) :
    func()
 
print(a)

# lambda expressionn : 이름 없이 함수 만드는 법
# lambda 매개변수 : 반환값
print((lambda a,b : a+b)(3,7))