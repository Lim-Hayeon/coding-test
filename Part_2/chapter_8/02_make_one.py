# 정수 x가 주어질 때 할 수 있는 연산은 4가지
# 5로 나누어 떨어지면 5로 나누기
# 3으로 나누어 떨어지면 3으로 나누기
# 2로 나누어 떨어지면 2로 나누기
# -1

d = [0] * 30
x = int(input())

d[1] = 0
for i in range(2,x+1) :
    pro = []
    if i % 5 == 0 :
        pro.append(d[i//5]+1)
    if i % 3 == 0 :
        pro.append(d[i//3]+1)
    if i % 2 == 0 :
        pro.append(d[i//2]+1)
    pro.append(d[i-1]+1)
    d[i] = min(pro)
print(d[x])
