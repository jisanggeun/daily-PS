import sys
input = lambda: sys.stdin.readline().rstrip()

n, k = map(int, input().split())
coin = list(int(input()) for _ in range(n))
dp = [0 for _ in range(k + 1)]

# 0을 만드는 경우의 수 = 1 (아무것도 안고름)
dp[0] = 1

# dp[i] == 금액 i를 만드는 경우의 수
# dp[i] = dp[i] + dp[i - coin] 
for i in coin:
    for j in range(k + 1):
        if i <= j:
            dp[j] = dp[j] + dp[j - i]

print(dp[k])
#print(n, k)
#print(coin_info)
#print(dp)