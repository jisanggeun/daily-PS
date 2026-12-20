import sys
input = lambda: sys.stdin.readline().rstrip()

n, k = map(int, input().split())

INF = float('inf')
dp = [INF for _ in range(100001)]
dp[n] = 0

# dp[i] == i까지 가는 최소 cost
# dp[i] = min(dp[i], dp[i/2], dp[i - 1] + 1, dp[(i + 1) // 2] + 1)

for i in range(n, 0, -1): # n 이전에 있는 건 -1 밖에 안되므로, cost 채움
    dp[i - 1] = dp[i] + 1

for i in range(n, 100001): # n 이후에 있는 건 작은 값부터 채움
    if i % 2 == 0: # 짝수 == i // 2에서 점프하거나, i - 1에서 한칸 앞으로 감
        dp[i] = min(dp[i], dp[i // 2], dp[i - 1] + 1)
    else: # 홀수 == i - 1에서 한칸 앞으로 가거나, (i + 1) // 2에서 점프 후 한칸 뒤로 감 (dp[i + 1]은 작은값부터 채우는데 i + 1은 아직 채우지 않아 모름) 
        dp[i] = min(dp[i], dp[i - 1] + 1, dp[(i + 1) // 2] + 1)

print(dp[k])    

#print(n, k)