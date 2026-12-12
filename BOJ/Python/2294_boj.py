import sys
input = lambda: sys.stdin.readline().rstrip()

n, k = map(int, input().split())
coin = list(int(input()) for _ in range(n))

INF = float('inf')
dp = [INF for _ in range(k + 1)]

# dp[i] == 금액 i를 만드는 동전의 최소 개수
'''
dp[15] = dp[10] + dp[5] = dp[5] + dp[5] + dp[5]
       = dp[14] + dp[1] = dp[...] + dp[1]
       = dp[3] + dp[12] 등등 
       -> 최소 개수를 구해야하니까, min 사용
'''
# dp[i] = min(dp[i], dp[i - coin] + dp[coin])
dp[0] = 0

for i in coin:
    if i <= k:
        dp[i] = 1
    for j in range(k + 1):
        if i <= j:
            dp[j] = min(dp[j], dp[j - i] + dp[i])

if dp[k] == INF:
    print(-1)
else: 
    print(dp[k])

#print(n, k)
#print(coin)