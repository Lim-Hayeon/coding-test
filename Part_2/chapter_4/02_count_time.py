# [시각]
# 정수 N을 입력받아, 00시 00분 00초부터 N시 59분 59초까지의
# 모든 시각 중 3이 하나라도 들어간 경우의 수 구하기
end_h = int(input())

end_m, end_s = 59, 59
cnt = 0

for h in range(end_h+1) :
    for m in range(end_m+1) :
        for s in range(end_s+1) :
            if "3" in str(h) + str(m) + str(s):
                cnt += 1

print(cnt)

#5
# 11475