# 8x8 체스판에서 움직일 수 있는 나이트 위치 개수 세기
# input : a1
# output : 2

start = input()
x = start[:1]
# x = ord(start[0]) - ord('a') + 1 도 가능
y = start[-1:]

alps = ["a","b","c","d","e","f","g","h"]
nums = ["1","2","3","4","5","6","7","8"]
steps = [(2,1),(2,-1),(-2,1),(-2,-1),(1,2),(1,-2),(-1,2),(-1,-2)]

x = nums[alps.index(x)]
count = 0

for dx,dy in steps : 
    nx, ny = int(x) + dx , int(y) + dy
    if nx > 8 or nx < 1 or ny > 8 or ny < 1 :
        continue
    else :
        count+=1

print(count)


