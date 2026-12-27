# 떡 절단기 높이 지정시 그보다 긴 떡은 해당 높이만큼 잘리고, 잘려나간 떡을 손님이 가져가게됨
# 첫째 줄에 떡의 개수 n, 요청한 떡의 길이 m
# 둘째 줄에는 떡의 개별 높이 주어짐. 떡 높이의 총합은 항상 m 이상
# 적어도 m 만큼의 떡을 가져가기 위해 절단기에 설정할 수 있는 최대 높이 출력

# Parametric Search (파라메트릭 서치)
# 최적화 문제를 *결정 문제*로 해결
#   * 결정 문제 : 예 또는 아니오로 답하는 문제
# 절단기의 높이 최대 10억이므로 순차 탐색 불가

n,m = map(int,input().split())
dduck = list(map(int,input().split()))

# end : 절단이 높이 최대
def make_dduck(dduck,m,start,end) :
    while start <= end :
        mid = (start+end)//2
        total = sum(h-mid for h in dduck if h > mid)
        if total >= m :
            result = mid 
            # 최대값을 result로 저장해둬야함 -> mid를 
            start = mid + 1
        else :
            end = mid - 1
    return result
            

start = 0
end = max(dduck)
print(make_dduck(dduck,m,start,end))
