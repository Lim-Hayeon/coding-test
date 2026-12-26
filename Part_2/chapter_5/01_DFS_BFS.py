# 1-1. stack
# --------------------------------------------------
# 선입후출

stack = []

stack.append(7)
stack.append(2)
stack.append(3)
stack.append(7)
stack.pop()
stack.append(1)
stack.append(4)
stack.pop()

print(stack)
print(stack[::-1]) # 역순 출력

# 1-2. Queue
# --------------------------------------------------
# Appendix_A 참고
# 선입선출

from collections import deque
queue = deque()
queue.append(7)
queue.append(2)
queue.append(3)
queue.append(7)
queue.popleft()
queue.append(1)
queue.append(4)
queue.popleft()

print(queue)
queue.reverse()
print(queue)
print(list(queue)) # list로 변환

# 1-3. 재귀함수
# --------------------------------------------------
# def recursive_function() :
#    print("재귀 함수 호출")
#    recursive_function()
# recursive_function()

def factorial(n) :
    result = 1
    for i in range(1,n+1) :
        result *= i

    print(result)

factorial(4)

def factorial_recursive(n) :
    if n <= 1 :
        return 1
    return n*factorial_recursive(n-1)
print(factorial_recursive(4))