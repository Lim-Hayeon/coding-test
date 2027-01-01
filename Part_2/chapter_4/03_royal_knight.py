# 8x8 체스판에서 움직일 수 있는 나이트 위치 개수 세기
# input : a1
# output : 2

# x = ord(start[0]) - ord('a') + 1 도 가능

start = input()
x = ord(start[0]) - ord('a') + 1
y = int(start[1])

goto = [(2,1),(2,-1),(-2,1),(-2,-1),(1,2),(1,-2),(-1,2),(-1,-2)]
cnt = 0
for dx, dy in goto:
    nx, ny = x + dx, y + dy
    if 1 <= nx <= 8 and 1 <= ny <= 8:
        cnt += 1
print(cnt)

# ord(문자): 문자 하나를 유니코드 번호(정수)로 바꿔주는 내장 함수
#   ord('a') = 97, ord('b') = 98, ... ord('h') = 104
# 알파벳은 번호가 연속이라 'a'를 빼고 1을 더하면 순서가 나옴
#   ord('a') - ord('a') + 1 = 1
#   ord('c') - ord('a') + 1 = 3
# 대문자는 번호가 다름: ord('A') = 65
# 반대 함수는 chr(번호): chr(97) = 'a'
# 주의: 두 글자 이상 넣으면 TypeError (ord('ab') 불가)