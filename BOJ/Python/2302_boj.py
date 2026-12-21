import sys
input = lambda: sys.stdin.readline().rstrip()

n = int(input())
m = int(input())
a = list(int(input()) for _ in range(m))

seat = [0 for _ in range(n + 1)]

for i in range(m):
    seat[a[i]] = 2

# dp[i] == i번째 좌석까지 앉을 수 있는 방법의 경우의 수
# dp[i] = dp[i - 1] + dp[i - 2]
dp = [0 for _ in range(n + 1)]
dp[0], dp[1] = 1, 1

for i in range(n + 1):
    if seat[i] == 2: # VIP면 dp[i] = 1로 초기화해야함
        dp[i] = 1
        if i + 1 <= n: # 범위 안이면 dp[i + 1] = 1로 초기화
            dp[i + 1] = 1
    
    elif i >= 2: # 경우의 수 계산
        if seat[i - 1] != 2:
            dp[i] = dp[i - 1] + dp[i - 2]

result = 1

for i in a: # a는 VIP list, VIP 바로 앞 칸 dp[i - 1]이 앞 VIP와 이번 VIP 사이 구역 하나의 경우의 수이므로 곱함 
    result *= dp[i - 1]

result *= dp[n] # 마지막 구역 경우의 수 곱함

#print(n, m)
#print(a)
#print(dp)
print(result)