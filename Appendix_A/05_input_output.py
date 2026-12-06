# ==================================================
# 1. Input
# ==================================================

# 입력받은 데이터 정수 list로 만드는법
# list(map(int, input().split()))
n = int(input())
data = list(map(int, input().split()))

data.sort(reverse = True)
print(data)

# input 데이터 입력하는 법
a,b,c = map(int, input().split())
print(a,b,c)

# sys.stdin.readline().rstrip() <- input() 보다 빠름
# sys.stdin.readline() : 한 줄 읽기 \n 포함
# input : "hello\n"
# rstrip() : "hello"
import sys
data = sys.stdin.readline().rstrip()
print(data)

# ==================================================
# 2. Output
# ==================================================
# print(a,b) : 기본적으로 띄어쓰기로 출력
answer = 7
# print("출력 값은 " + answer + "입니다") -> num과 str은 더할 수 없음
print("출력 값은 " + str(answer) + "입니다")
print("출력 값은 ", answer, "입니다")

#f-string : 문자열 안에 변수나 식을 바로 끼워 넣는 방법
print(f"출력 값은 {answer}입니다")