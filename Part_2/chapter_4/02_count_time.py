end_h = int(input())

end_m, end_s = 59, 59
cnt = 0

for h in range(end_h+1) :
    for m in range(end_m+1) :
        for s in range(end_s+1) :
            if "3" in str(h) + str(m) + str(s):
                cnt += 1

print(cnt)